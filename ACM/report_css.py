# report_css.py
# Dim-dark, high-contrast theme for charts + tables.
# Inspired by neutral Power BI palettes; keeps text very readable.

def get_css() -> str:
    return """
/* Layout */
body { background:#0b0f14; color:#e5e7eb; font-family:Segoe UI, Roboto, Arial, sans-serif; margin:0; }
main { max-width:1200px; margin:22px auto; padding:0 18px; }
h1,h2,h3 { color:#f3f4f6; margin:0 0 10px 0; }
.section { background:#111827; padding:16px 18px; border-radius:12px; border:1px solid #1f2937; box-shadow:0 1px 2px rgba(0,0,0,.16); margin:12px 0; }
.small { color:#a3b2c2; font-size:12px; }

/* KPI grid */
.kpis { display:grid; grid-template-columns: repeat(5, 1fr); gap:12px; }
.kpi { background:#0f172a; border:1px solid #1f2937; border-radius:12px; padding:12px; }
.kpi .title { font-size:12px; color:#94a3b8; }
.kpi .value { font-size:20px; font-weight:600; margin-top:4px; color:#e5e7eb; }

/* Tables */
table { border-collapse:collapse; width:100%; max-width:1100px; }
th, td { border:1px solid #334155; padding:8px; text-align:left; }
thead th { background:#0f172a; color:#e5e7eb; }
tbody tr:nth-child(even) td { background:#0b1220; }

/* Charts (PNG data URIs) */
img.chart { width:100%; border:1px solid #334155; border-radius:10px; background:#0f172a; }

/* Inline glossary terms */
.term { font-weight:600; color:#93c5fd; }
"""
