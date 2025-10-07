# report_css.py
# Light, readable theme for a charts+tables-only report (no cards/JS).
# Keep selectors generic so HTML can stay simple.

def get_css() -> str:
    return """
/* Layout */
body { background:#f7f7fb; color:#0f172a; font-family:Segoe UI, Roboto, Arial, sans-serif; margin:0; }
main { max-width:1200px; margin:22px auto; padding:0 18px; }
h1,h2,h3 { color:#0f172a; margin:0 0 10px 0; }
.section { background:#ffffff; padding:14px 16px; border-radius:10px; border:1px solid #e5e7eb; box-shadow:0 1px 2px rgba(0,0,0,.04); margin:12px 0; }
.small { color:#475569; font-size:12px; }

/* KPI grid */
.kpis { display:grid; grid-template-columns: repeat(5, 1fr); gap:12px; }
.kpi { background:#ffffff; border:1px solid #e5e7eb; border-radius:10px; padding:12px; }
.kpi .title { font-size:12px; color:#64748b; }
.kpi .value { font-size:20px; font-weight:600; margin-top:4px; color:#0f172a; }

/* Tables */
table { border-collapse:collapse; width:100%; max-width:1100px; }
th, td { border:1px solid #e5e7eb; padding:8px; text-align:left; }
thead th { background:#f1f5f9; }
tbody tr:nth-child(even) td { background:#fafafa; }

/* Charts (PNG data URIs) */
img.chart { width:100%; border:1px solid #e5e7eb; border-radius:8px; background:#fff; }

/* Inline glossary terms */
.term { font-weight:600; color:#334155; }
"""
