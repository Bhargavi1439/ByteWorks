import json
from pathlib import Path
REPORTS_DIR = Path('./reports')
REPORTS_DIR.mkdir(exist_ok=True)
def save_report(report: dict):
    rid = report['report_id']
    p = REPORTS_DIR / f"{rid}.json"
    p.write_text(json.dumps(report, indent=2))
def get_report(report_id: str):
    p = REPORTS_DIR / f"{report_id}.json"
    if not p.exists():
        return {"error":"not found"}
    return json.loads(p.read_text())
