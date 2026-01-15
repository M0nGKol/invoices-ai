from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class InvoiceCreate(BaseModel):
    original_filename: str
    stored_filename: str
    content_type: str
    file_size: int
class InvoiceResponse(BaseModel):
    invoice_id: str
    status: str
    created_at: datetime