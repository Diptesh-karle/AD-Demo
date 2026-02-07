'''
from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse
from passlib.hash import bcrypt
from .security import create_session, generate_csrf
import os

router = APIRouter()

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD_HASH = bcrypt.hash("adminpassword")  # change this later

@router.get("/login")
def login_page(request: Request):
    csrf = generate_csrf()
    return request.app.templates.TemplateResponse("login.html", {"request": request, "csrf": csrf})

@router.post("/login")
def login(request: Request, username: str = Form(...), password: str = Form(...), csrf_token: str = Form(...)):
    from .security import validate_csrf
    validate_csrf(csrf_token)

    if username == ADMIN_USERNAME and bcrypt.verify(password, ADMIN_PASSWORD_HASH):
        response = RedirectResponse("/dashboard", status_code=302)
        response.set_cookie("session", create_session(username), httponly=True)
        return response

    return RedirectResponse("/login?error=1", status_code=302)

@router.get("/logout")
def logout():
    response = RedirectResponse("/login")
    response.delete_cookie("session")
    return response
'''