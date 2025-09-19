from fastapi import APIRouter, UploadFile, File
from fastapi import BackgroundTasks
import os
from services.processor import enqueue_process
router = APIRouter()
UPLOAD_DIR = os.environ.get('UPLOAD_DIR', './uploads')
os.makedirs(UPLOAD_DIR, exist_ok=True)
@router.post("/file")
async def upload_file(file: UploadFile = File(...), background_tasks:
BackgroundTasks = None):
    dest = os.path.join(UPLOAD_DIR, file.filename)
    with open(dest, 'wb') as f:
     content = await file.read()
     f.write(content)
# Enqueue processing
    if background_tasks is not None:
     background_tasks.add_task(enqueue_process, dest)
    else:
        enqueue_process(dest)
    return {"status":"uploaded", "filename": file.filename}
