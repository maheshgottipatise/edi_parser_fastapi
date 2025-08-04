
from fastapi import FastAPI, File, UploadFile, HTTPException
from app.utils import detect_transaction_type
from app.parsers import edi_850, edi_846, edi_810, edi_856

app = FastAPI()

@app.post("/upload/")
async def upload_edi(file: UploadFile = File(...)):
    content = (await file.read()).decode('utf-8')
    transaction_type = detect_transaction_type(content)

    if transaction_type == '850':
        return edi_850.parse(content)
    elif transaction_type == '846':
        return edi_846.parse(content)
    elif transaction_type == '810':
        return edi_810.parse(content)
    elif transaction_type == '856':
        return edi_856.parse(content)
    else:
        raise HTTPException(status_code=400, detail="Unsupported transaction type")
