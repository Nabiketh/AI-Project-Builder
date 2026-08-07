from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from generator import generate_project_scaffold

app = FastAPI(title="AI Project Builder API")

project_root = Path(__file__).resolve().parent.parent
frontend_dir = project_root / "frontend"

app.mount("/static", StaticFiles(directory=frontend_dir), name="static")


class ProjectRequest(BaseModel):
    prompt: str


@app.get("/")
def serve_index():
    return FileResponse(frontend_dir / "index.html")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/generate")
def generate_project(request: ProjectRequest):
    return generate_project_scaffold(request.prompt)
