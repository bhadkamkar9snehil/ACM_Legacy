"""
report_main.py (rewritten)

Simple, human-readable report focused on the test data itself.
Outputs acm_report.html in ART_DIR.
"""

import os
from typing import Optional, List
import numpy as np
import pandas as pd

from report_html import wrap_html, section, table, chart, kpi_grid
from report_charts import raw_tag_panels, drift_bars, events_timeline_strip, FUSED_TAU

ART_DIR = os.environ.get("ACM_ART_DIR", r"C:\\Users\\bhadk\\Documents\\CPCL\\ACM\\acm_artifacts")
TITLE = "Asset Condition Report"


def _safe_read_csv(path, **kw):
    return pd.read_csv(path, **kw) if (path and os.path.exists(path)) else None


def _pick_top_variance_tags(raw: pd.DataFrame, k: int = 6) -> List[str]:
    if raw is None or raw.empty:
        return []
    num = raw.select_dtypes(include=[np.number])
    if num.empty:
        return []
    v = num.var().sort_values(ascending=False)
    return v.head(min(k, len(v))).index.tolist()


def _simple_stats(raw: pd.DataFrame, tags: List[str]) -> pd.DataFrame:
    rows = []
    if raw is None or raw.empty:
        return pd.DataFrame(columns=["Tag","Min","Median","Max","Std","P95","Missing%"])
    for t in tags:
        if t not in raw.columns:
            continue
        s = pd.to_numeric(raw[t], errors="coerce")
        n = len(s)
        rows.append({
            "Tag": t,
            "Min": f"{np.nanmin(s):.3f}" if n else "",
            "Median": f"{np.nanmedian(s):.3f}" if n else "",
            "Max": f"{np.nanmax(s):.3f}" if n else "",
            "Std": f"{np.nanstd(s):.3f}" if n else "",
            "P95": f"{np.nanpercentile(s.dropna(),95):.3f}" if s.dropna().size else "",
            "Missing%": f"{100.0*s.isna().mean():.2f}%",
        })
    return pd.DataFrame(rows)


def build_report():
    # Load data
    resampled = _safe_read_csv(os.path.join(ART_DIR, "acm_resampled.csv"), index_col=0, parse_dates=True)\n    scored = _safe_read_csv(os.path.join(ART_DIR, "acm_scored_window.csv"), index_col=0, parse_dates=True)
    events = _safe_read_csv(os.path.join(ART_DIR, "acm_events.csv"), parse_dates=["Start","End"])
    drift = _safe_read_csv(os.path.join(ART_DIR, "acm_drift.csv"))
    equip = _safe_read_csv(os.path.join(ART_DIR, "acm_equipment_score.csv"))
    masks = _safe_read_csv(os.path.join(ART_DIR, "acm_context_masks.csv"))

    # KPIs (ASCII only)
    idx = resampled.index if resampled is not None and not resampled.empty else None
    t0 = str(idx.min()) if idx is not None else "NA"
    t1 = str(idx.max()) if idx is not None else "NA"
    rows_n = len(resampled) if resampled is not None else 0
    events_n = len(events) if events is not None else 0
    equip_score = None
    if equip is not None and "EquipmentScore" in equip.columns and not equip.empty:
        try:
            equip_score = float(equip["EquipmentScore"].iloc[0])
        except Exception:
            equip_score = None
    mask_cov = None
    if masks is not None and not masks.empty and "Mask" in masks.columns:
        try:
            mask_cov = 100.0 * float(masks["Mask"].astype(int).sum()) / max(1, len(masks))
        except Exception:
            mask_cov = None

    kpis = [
        ("Window", f"{t0} -> {t1}"),
        ("Rows", f"{rows_n:,}"),
        ("Events", events_n),
        ("Mask %", f"{mask_cov:.2f}%" if mask_cov is not None else "-"),
    ]
    if equip_score is not None:
        kpis.insert(0, ("Equipment Score", f"{equip_score:.1f}"))

    body = ""
    body += kpi_grid(kpis)

    # Events timeline strip (no model curves)
    if idx is not None:
        body += section("Events Timeline", chart(events_timeline_strip(idx, events)))

    # Simple raw panels and issues table
    tags = _pick_top_variance_tags(resampled, 6)\n    if tags:\n        anom_idx = None\n        if scored is not None and not scored.empty and "FusedScore" in scored.columns:\n            try:\n                anom_idx = scored.index[scored["FusedScore"] >= float(FUSED_TAU)]\n            except Exception:\n                anom_idx = None\n        body += section("Simple Trends (Raw Test Data)", chart(raw_tag_panels(resampled, tags, events, anomalies=anom_idx)))
        stats = _simple_stats(resampled, tags)
        if not stats.empty:
            body += section("Simple Issues (Selected Tags)", table(list(stats.columns), stats.values.tolist()))

    # Drift view (optional)
    if drift is not None and not drift.empty and {"Tag","DriftZ"}.issubset(drift.columns):
        body += section("Drift (Top 20)", chart(drift_bars(drift, 20)))
        top = drift.dropna(subset=["DriftZ"]).sort_values("DriftZ", ascending=False).head(20)[["Tag","DriftZ"]]
        body += section("Drift - Table", table(["Tag","DriftZ"], [[t, f"{z:.2f}"] for t, z in top.itertuples(index=False)]))

    # Glossary
    body += section("Glossary", table([
        "Item","Meaning"
    ], [
        ["Events","Intervals where anomalies were grouped (shaded on charts)"],
        ["Simple Trends","Raw test signals (no model output), native scales"],
        ["DriftZ","Shift in a tag's distribution vs training baseline (higher is stronger)"],
    ]))

    html = wrap_html(TITLE, body)
    out = os.path.join(ART_DIR, "acm_report.html")
    os.makedirs(ART_DIR, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("Report:", out)
    return out


if __name__ == "__main__":
    build_report()




