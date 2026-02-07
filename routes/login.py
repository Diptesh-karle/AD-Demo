from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from app.security import verify_admin_password , create_session , generate_csrf

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")  # define templates here

@router.get("/login")
def login_page(request: Request):
    csrf = generate_csrf()
    return templates.TemplateResponse("login.html", {"request": request, "csrf": csrf})

@router.post("/login")
def login_action(request: Request, username: str = Form(...), password: str = Form(...),csrf_token: str = Form(...)):
    from app.security import validate_csrf

    # Validate CSRF
    try:
        validate_csrf(csrf_token)
    except:
        return templates.TemplateResponse("login.html", {
            "request": request,
            "error": "Invalid session, please try again."
        })
    
    #validate admin credentials
    if verify_admin_password(username, password):
        session_token = create_session(username)
        response = RedirectResponse("/dashboard", status_code=302)
        response.set_cookie(
            key="session",
            value=session_token,
            httponly=True,
            secure=False,      # change to True in production
            samesite="Lax",
            max_age=3600
        )
        return response
    # Invalid login → re-render with error
    return templates.TemplateResponse("login.html", {
        "request": request, 
        "error": "Invalid username or password"
        })
