from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routes import dashboard, login, ad_actions , group_management , upload_preview , reports
from app.security import validate_session
import os

app = FastAPI() #fastapi created
# Templates & static files
app.templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Include routers
app.include_router(login.router)
app.include_router(ad_actions.router)
app.include_router(dashboard.router)
app.include_router(group_management.router)
app.include_router(upload_preview.router)
app.include_router(reports.router)

# Session config
SESSION_EXPIRY = int(os.getenv("SESSION_EXPIRY_MINUTES", 30) * 60)

# ----------------- Middleware (session checking) -----------------
@app.middleware("http")
async def session_middleware(request: Request, call_next):
    path = request.url.path
    #print("REQUEST PATH:", path)

    # Skip login/logout
    if path.startswith("/login") or path.startswith("/logout") or path.startswith("/static"):
        response = await call_next(request)
        return response

    session_cookie = request.cookies.get("session")
    if not session_cookie:
        return RedirectResponse("/login")

    try:
        validate_session(session_cookie, SESSION_EXPIRY)
    except:
        # Expired or invalid
        response = RedirectResponse("/login")
        response.delete_cookie("session")
        return response

    response = await call_next(request)
    return response

# ----------------- Root redirect -----------------
@app.get("/")
def root():
    return RedirectResponse("/login")

