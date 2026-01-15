from fastapi import UploadFile, HTTPException
from app.core.config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB

def validate_file(file: UploadFile):
    if not file.filename:
        raise HTTPException(status_code=400, detail="File must have a name")

    ext = file.filename.split(".")[-1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {ext}"
        )

def validate_file_size(size_bytes: int):
    max_bytes = MAX_FILE_SIZE_MB * 1024 * 1024
    if size_bytes > max_bytes:
        raise HTTPException(
            status_code=400,
            detail="File too large"
        )
