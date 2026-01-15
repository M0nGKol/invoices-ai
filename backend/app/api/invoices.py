from fastapi import APIRouter, UploadFile, File
import os
import uuid
from datetime import datetime

from app.utils.file_utils import validate_file, validate_file_size
from app.core.config import UPLOAD_DIR
from app.models.invoice import InvoiceResponse
router = APIRouter(prefix = "/invoices")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload",response_model=InvoiceResponse)
async def upload_invoice(file: UploadFile = File(...)):
    validate_file(file)

    content = await file.read()
    validate_file_size(len(content))

    #Store File
    file_ext = file.filename.split(".")[-1]
    stored_filename = f"{uuid.uuid4()}.{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, stored_filename)

    with open(file_path, "wb") as f:
        f.write(content)

    return InvoiceResponse(
        invoice_id = stored_filename,
        status = "pending",
        created_at = datetime.now()
    )