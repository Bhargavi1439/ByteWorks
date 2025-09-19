from fastapi import APIRouter
from services.processor import analyze_documents, list_reports
router = APIRouter()
@router.post("/run")
def run_analysis(payload: dict):
# payload: {"files": ["/path/to/file1", "/path/to/file2"]}
    files = payload.get('files', [])
    report = analyze_documents(files)
    return report
@router.get("/reports")
def get_reports():
    return list_reports()
