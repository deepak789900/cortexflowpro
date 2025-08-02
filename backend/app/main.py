from fastapi import FastAPI, Depends, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from app.routes import log_routes, analyze, petri_image_download
from app.core.database import get_db
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="CortexFlow Backend")

# ─── CORS ──────────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Static File Serving ───────────────────────────────────────────────────────
STATIC_DIR = os.path.join(os.path.dirname(__file__), "..", "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# ─── Health and DB Check ───────────────────────────────────────────────────────
@app.get("/")
async def health_check():
    return {"status": "ok", "message": "CortexFlow Backend Running"}

@app.get("/db-test")
def test_db_connection(db: Session = Depends(get_db)):
    return {"status": "Database connection OK"}

# ─── Routers ───────────────────────────────────────────────────────────────────
app.include_router(log_routes.router, prefix="/api/logs", tags=["Log Upload"])
app.include_router(analyze.router, prefix="/api/analyze", tags=["Process Mining"])
app.include_router(petri_image_download.router, prefix="/api", tags=["Petri Net Download"])
