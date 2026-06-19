from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pathlib import Path

router = APIRouter(tags=["pages"])

# templates в КОРНЕ проекта
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
templates = Jinja2Templates(directory=str(ROOT_DIR / "templates"))


@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})