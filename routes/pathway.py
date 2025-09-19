from fastapi import APIRouter
from services.processor import pathway_update_trigger
router = APIRouter()
@router.post("/webhook")
def pathway_webhook(payload: dict):
# Simulate Pathway notifying of a new policy doc or update
    pathway_update_trigger(payload)
    return {"status":"received"}
