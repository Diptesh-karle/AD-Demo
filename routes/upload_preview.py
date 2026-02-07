#from flask import request, jsonify
from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
from io import BytesIO

#app = FastAPI()
router = APIRouter()

@router.post("/upload-users")
async def upload_users(file: UploadFile = File(...)):
    contents = await file.read()

    try:
        if file.filename.endswith(".csv"):
            df = pd.read_csv(BytesIO(contents))
        else:
            df = pd.read_excel(BytesIO(contents))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid file format")

    if "SGID" not in df.columns:
        raise HTTPException(status_code=400, detail="Missing SGID column")

    users = (
        df["SGID"]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
        .tolist()
    )

    return {"users": users}