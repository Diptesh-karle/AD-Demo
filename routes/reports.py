from fastapi.responses import StreamingResponse 
from fastapi import APIRouter
import io
import pandas as pd
#from app.routes.group_management import LAST_REPORT
from app.state import LAST_REPORT

router = APIRouter()
@router.get("/reports/last/download-xlsx")
def download_last_report_xlsx():
    print("DEBUG DOWNLOAD LAST_REPORT:", LAST_REPORT)

    if not LAST_REPORT:
        return {"error":"Report not available"}

    df = pd.DataFrame(LAST_REPORT)

    output = io.BytesIO()
    with pd.ExcelWriter(output , engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="AD_Report")

    output.seek(0)

    return StreamingResponse(
            output,
             media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition": "attachment; filename=ad_group_operation_report.xlsx"
        }
        )
    print("DOWNLOADING REPORT:", LAST_REPORT)
    print("STATE LIST ID:", id(LAST_REPORT))

