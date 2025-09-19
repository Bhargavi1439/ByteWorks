from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import upload, analyze, reports, pathway
app = FastAPI(title="Smart Doc Checker - Backend")
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)
app.include_router(upload.router, prefix="/upload")
app.include_router(analyze.router, prefix="/analyze")
app.include_router(reports.router, prefix="/reports")
app.include_router(pathway.router, prefix="/pathway")
@app.get("/")
def home():
    return {"msg":"Smart Doc Checker backend running"}