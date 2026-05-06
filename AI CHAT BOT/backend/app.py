from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from backend.config import Settings
from backend.routes import chat

app = FastAPI(title="AI Chatbot", version="1.0")
frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
settings = Settings()
allowed_origins = [origin.strip() for origin in settings.frontend_origins.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api")

@app.get("/health")
async def health_check():
    return {"status": "ok"}

app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
