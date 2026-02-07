from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from app.ad_utils import remove_user_from_group , add_user_to_group
from app.security import validate_session, generate_csrf, validate_csrf
import os

router = APIRouter()

SESSION_EXPIRY = int(os.getenv("SESSION_EXPIRY_MINUTES", 30) * 60)

def check_session(request: Request):
    session = request.cookies.get("session")
    if not session:
        return False
    try:
        validate_session(session, SESSION_EXPIRY)
        return True
    except:
        return False

# ----------------- Add User -----------------
@router.get("/add-user-to-group")
def add_user_page(request: Request):
    if not check_session(request):
        return RedirectResponse("/login")
    csrf = generate_csrf()
    return request.app.templates.TemplateResponse("add-user.html", {"request": request, "csrf": csrf})

@router.post("/add-user-to-group")
def add_user_action(
    request: Request,
    firstname: str = Form(...),
    lastname: str = Form(...),
    username: str = Form(...),
    password: str = Form(...),
    email: str = Form(None),
    groups: str = Form(None),  # comma-separated CNs
    csrf_token: str = Form(...)
):
    validate_csrf(csrf_token)
    if not check_session(request):
        return RedirectResponse("/login")
'''
    create_user(username=username, firstname=firstname, lastname=lastname, password=password, email=email)

    if groups:
        for group_cn in [g.strip() for g in groups.split(",")]:
            add_to_group(username=username, group_cn=group_cn)

    return RedirectResponse("/dashboard", status_code=302)
'''
# ----------------- Remove User -----------------
@router.get("/remove-user-from-group")
def remove_user_page(request: Request):
    if not check_session(request):
        return RedirectResponse("/login")
    csrf = generate_csrf()
    return request.app.templates.TemplateResponse("remove-user.html", {"request": request, "csrf": csrf})

@router.post("/remove-user-from-group")
def remove_user_action(request: Request, username: str = Form(...), csrf_token: str = Form(...)):
    validate_csrf(csrf_token)
    if not check_session(request):
        return RedirectResponse("/login")

    #delete_user(username)
    return RedirectResponse("/dashboard", status_code=302)

# ----------------- Group Management -----------------
'''
@router.get("/group-management")
def group_page(request: Request):
    if not check_session(request):
        return RedirectResponse("/login")
    csrf = generate_csrf()
    return request.app.templates.TemplateResponse("group_management.html", {"request": request, "csrf": csrf})

@router.post("/group-management")
def group_action(request: Request, username: str = Form(...), group: str = Form(...), csrf_token: str = Form(...)):
    validate_csrf(csrf_token)
    if not check_session(request):
        return RedirectResponse("/login")

    #add_to_group(username, group)
    return RedirectResponse("/dashboard", status_code=302)
'''