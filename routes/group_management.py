#Docstring for app.routes.group_management
from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from app.ad_utils import add_user_to_group, remove_user_from_group , get_all_groups
from app.security import generate_csrf
import os
from app.state import LAST_REPORT

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/group-management")
def page_group_management(request: Request):
    print(os.getenv('AD_GC_HOST'))
    groups = get_all_groups()  # from AD
    #csrf = generate_csrf()
    return templates.TemplateResponse("group-management.html", 
                                      {"request": request, "groups": groups})

@router.post("/group/manage")
def group_action(request: Request, 
                 username: str = Form(...),
                 group: str = Form(...), 
                 action: str = Form(...)):
    print(username)
    print(group)

    raw = username.replace("|",",")
    users = []

    for part in raw.split(","):
        for line in part.splitlines():
            u = line.strip()
            if u:
                users.append(u)

    # delete duplicates
    seen = set()
    users = [u for u in users if not (u in seen or seen.add(u))]

    print("parsed users:",users)

    #success = []
    #failed = []
    report_rows = []
    #global LAST_REPORT
    #LAST_REPORT = []
    
    #LAST_REPORT = report_rows

    LAST_REPORT.clear()
   

    BATCH_SIZE = 25
 
    for i in range(0, len(users), BATCH_SIZE):
        batch = users[i:i+BATCH_SIZE]

    for user in batch:     
        try:
            if action == "add":
               result = add_user_to_group(user, group)
               action_word = "Added"
            else:
               result = remove_user_from_group(user, group)
               action_word = "Removed"
            if result:
                #success.append(user)
                status = action_word
            elif isinstance(result,str):
                status = result
            else:
                #failed.append(f"{user}: operation failed")
                status = "Failed"
        except Exception as e:
            #failed.append(f"{user}: {str(e)}")
            status = f"error:{str(e)}"

        report_rows.append({
            "SGID": user,
            "Status": status
        })

    import time
    time.sleep(1)

    LAST_REPORT.extend(report_rows)
    print("DEBUG LAST_REPORT:", LAST_REPORT)
    print("POPULATING REPORT:", report_rows)
    print("STATE LIST ID:", id(LAST_REPORT))

    groups = get_all_groups()
    #msg = f"✅ {len(status)} users processed successfully."
    #if status:
        #msg += f" ❌ {len(status)} users failed:\n" + "\n".join(failed[:10])
        #if len(status) > 10:
            #msg += "\n...and more"


    #csrf = generate_csrf()
    return templates.TemplateResponse("group-management.html", {
        "request": request,
        "groups": groups,
        "message": result,
        "report": report_rows
        
    })



@router.get("/logout")
def dashboard(request: Request):
    return RedirectResponse("/login") and templates.TemplateResponse("login.html", {"request": request, "csrf": csrf})
    
    
    