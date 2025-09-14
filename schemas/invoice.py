# schemas/invoice.py
from pydantic import BaseModel
from datetime import date
from enum import Enum

class InvoiceStatus(str, Enum):
    pending = "pending"
    paid = "paid"

class InvoiceCreate(BaseModel):
    student_id: int
    fee_id: int
    due_date: date

class InvoiceResponse(InvoiceCreate):
    id: int
    status: InvoiceStatus
    rrr: str | None = None

    model_config = {"from_attributes": True}
