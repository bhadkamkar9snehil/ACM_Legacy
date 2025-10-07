# report_css.py
# Professional data science theme with high-contrast accents
# Optimized for chart readability and analytical clarity

def get_css() -> str:
    return """
/* Layout */
body { background:#0a0e14; color:#e8eaed; font-family:'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif; margin:0; line-height:1.6; }
main { max-width:1200px; margin:28px auto; padding:0 20px; }
h1,h2,h3 { color:#f0f4f8; margin:0 0 12px 0; font-weight:600; letter-spacing:-0.02em; }
h1 { font-size:32px; border-bottom:2px solid #00d9ff; padding-bottom:10px; }
h2 { font-size:24px; color:#00d9ff; }
.section { background:#13171f; padding:20px 24px; border-radius:10px; border:1px solid #1e2936; box-shadow:0 2px 8px rgba(0,0,0,.3); margin:18px 0; }
.small { color:#8b98a8; font-size:12px; font-family:'Roboto Mono', 'Courier New', monospace; }

/* KPI grid */
.kpis { display:grid; grid-template-columns: repeat(5, 1fr); gap:14px; }
.kpi { background:#0d1117; border:1px solid #21262d; border-radius:10px; padding:14px; transition:border-color 0.2s; position:relative; overflow:hidden; }
.kpi::before { content:''; position:absolute; top:0; left:0; right:0; height:3px; background:linear-gradient(90deg, #00d9ff, #7c3aed); }
.kpi .title { font-size:11px; color:#8b949e; text-transform:uppercase; letter-spacing:0.5px; font-weight:500; }
.kpi .value { font-size:22px; font-weight:700; margin-top:6px; color:#ffffff; font-family:'Inter', sans-serif; }

/* Tables */
table { border-collapse:collapse; width:100%; max-width:1100px; font-size:13px; }
th, td { border:1px solid #21262d; padding:10px 12px; text-align:left; }
thead th { background:#0d1117; color:#00d9ff; font-weight:600; text-transform:uppercase; font-size:11px; letter-spacing:0.5px; border-bottom:2px solid #00d9ff; }
tbody tr:nth-child(even) td { background:#0f1419; }
tbody tr:hover td { background:#161b22; }
tbody td { color:#c9d1d9; }

/* Charts (PNG data URIs) */
img.chart { width:100%; border:1px solid #21262d; border-radius:8px; background:#0d1117; box-shadow:0 4px 12px rgba(0,0,0,.4); }

/* Inline glossary terms */
.term { font-weight:600; color:#00d9ff; text-shadow:0 0 8px rgba(0,217,255,.3); }
"""