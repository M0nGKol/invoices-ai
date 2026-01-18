from fastapi import APIRouter, UploadFile, File
import os
import uuid
from datetime import datetime

from app.utils.file_utils import validate_file, validate_file_size
from app.core.config import UPLOAD_DIR
from app.models.invoice import InvoiceResponse
from app.services.ocr_services import OCRService


router = APIRouter(prefix = "/invoices")

OCR_OUTPUT_DIR = os.path.join(UPLOAD_DIR, "data", "ocr")
os.makedirs(OCR_OUTPUT_DIR, exist_ok=True)

@router.post("/upload",response_model=InvoiceResponse)
async def upload_invoice(file: UploadFile = File(...)):
    validate_file(file)

    content = await file.read()
    validate_file_size(len(content))

    file_ext = file.filename.split(".")[-1]
    stored_filename = f"{uuid.uuid4()}.{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, stored_filename)

    with open(file_path, "wb") as f:
        f.write(content)
    
    if file_ext == "pdf":
        ocr_text = OCRService.pdf_to_text(file_path)
    else: 
        from PIL import Image
        image = Image.open(file_path)
        ocr_text = OCRService.image_to_text(image)

    invoice_id = str(uuid.uuid4())
    ocr_file_path = os.path.join(OCR_OUTPUT_DIR, f"{invoice_id}.txt")
    with open(ocr_file_path, "w") as f:
        f.write(ocr_text)


    return InvoiceResponse(
        invoice_id=invoice_id,
        status="OCR_COMPLETED",
        created_at=datetime.utcnow()
    )