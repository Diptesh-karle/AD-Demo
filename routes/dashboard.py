from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from app.security import generate_csrf

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/dashboard")
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@router.get("/logout")
def dashboard(request: Request):
    #return templates.TemplateResponse("logout.html", {"request": request})
    csrf = generate_csrf()
    return RedirectResponse("/login") and templates.TemplateResponse("login.html", {"request": request, "csrf": csrf})
    #return RedirectResponse("/login")