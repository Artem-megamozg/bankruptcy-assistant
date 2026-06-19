from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import uvicorn
import sys
import os

# Фикс: добавляем корень проекта в PYTHONPATH
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.config import settings
from app.routers import chat, pages

# Определяем КОРЕНЬ ПРОЕКТА (где лежат static и templates)
ROOT_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="Bankruptcy Assistant",
    description="AI-ассистент для менеджеров КЦ по банкротству физических лиц",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Монтируем статику из КОРНЯ проекта
app.mount("/static", StaticFiles(directory=str(ROOT_DIR / "static")), name="static")

app.include_router(pages.router)
app.include_router(chat.router)


@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "Bankruptcy Assistant"}


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
    )