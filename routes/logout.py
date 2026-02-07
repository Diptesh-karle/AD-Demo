from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from app.security import generate_csrf

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")  # define templates here


@router.get("/logout")
def login_page(request: Request):
    csrf = generate_csrf()
    #return templates.TemplateResponse("login.html", {"request": request, "csrf": csrf})
    return RedirectResponse("/login") and templates.TemplateResponse("login.html", {"request": request, "csrf": csrf})
    #return RedirectResponse("/login")