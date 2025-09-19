import uuid
import json
from pathlib import Path
from .extractor import extract_text_from_file
from .contradiction import find_contradictions
from services.storage import save_report
REPORTS_DIR = Path('./reports')
REPORTS_DIR.mkdir(exist_ok=True)
def enqueue_process(file_path: str):
# For the skeleton we just store file path; in prod you'd use celery
    print(f"Enqueued: {file_path}")
def analyze_documents(files: list):
# files: list of filesystem paths
    docs = []
for p in files:
    txt = extract_text_from_file(p)
    docs.append({"path": p, "text": txt})
# find contradictions (returns list)
conflicts = find_contradictions(docs)
report = {
    "report_id": str(uuid.uuid4()),
    "documents": [Path(d['path']).name for d in docs],
    "conflicts": conflicts,
    "summary": f"{len(conflicts)} conflicts found"
    }
def analyze_documents(docs):
    save_report(report)
    return report
def list_reports():
    files = list(REPORTS_DIR.glob('*.json'))
    out = [json.loads(f.read_text()) for f in files]
    return out
def pathway_update_trigger(payload: dict):
# For demo: expect payload with {"file_path": "/path/to/new_doc"}
    file_path = payload.get('file_path')
    if not file_path:
        return
# Simple re-run against all existing reports or a fixed set
# In this skeleton, do nothing complex
print('Pathway update triggered for', file_path)