from fastapi import APIRouter
from services.storage import get_report
router = APIRouter()
@router.get("/{report_id}")
def fetch_report(report_id: str):
    return get_report(report_id)
