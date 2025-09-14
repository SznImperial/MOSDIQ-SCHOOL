# routes/invoices.py
from fastapi import APIRouter, Depends, HTTPException, Request, Header
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from models import Invoice, Fee, Student, InvoiceStatus
from schemas.invoice import InvoiceCreate, InvoiceResponse
from utils.remita import initiate_payment, verify_callback_signature
from utils.security import gen_order_id
from datetime import date

router = APIRouter(prefix="/invoices", tags=["Invoices"])

@router.get("/", response_model=List[InvoiceResponse])
def list_invoices(db: Session = Depends(get_db)):
    return db.query(Invoice).all()

@router.post("/create", response_model=InvoiceResponse)
def create_invoice(payload: InvoiceCreate, db: Session = Depends(get_db)):
    inv = Invoice(student_id=payload.student_id, fee_id=payload.fee_id, due_date=payload.due_date, status=InvoiceStatus.pending)
    db.add(inv)
    db.commit()
    db.refresh(inv)
    return inv

@router.post("/pay/{invoice_id}")
def pay_invoice(invoice_id: int, db: Session = Depends(get_db)):
    inv = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not inv:
        raise HTTPException(status_code=404, detail="Invoice not found")
    if inv.status == InvoiceStatus.paid:
        return {"message": "Already paid"}

    student = db.query(Student).filter(Student.id == inv.student_id).first()
    fee = db.query(Fee).filter(Fee.id == inv.fee_id).first()
    if not student or not fee:
        raise HTTPException(status_code=400, detail="Bad invoice relation")

    order_id = gen_order_id(prefix=f"INV{inv.id}-")
    resp = initiate_payment(order_id=order_id, amount=str(fee.amount), payer_name=f"{student.first_name} {student.surname}", payer_email=f"{student.admission_no}@mosdiq.local")
    rrr = resp.get("rrr") or resp.get("RRR")
    if rrr:
        inv.rrr = rrr
        db.add(inv)
        db.commit()
    return {"invoice_id": inv.id, "remita": resp}

@router.post("/remita/callback")
async def remita_callback(request: Request, x_signature: Optional[str] = Header(default=None), db: Session = Depends(get_db)):
    raw = await request.body()
    if not verify_callback_signature(raw, x_signature or ""):
        raise HTTPException(status_code=400, detail="Invalid signature")

    payload = await request.json()
    invoice_id = payload.get("invoiceId") or payload.get("invoice_id")
    status = (payload.get("status") or "").lower()

    inv = None
    if invoice_id:
        inv = db.query(Invoice).filter(Invoice.id == int(invoice_id)).first()
    else:
        rrr = payload.get("rrr") or payload.get("RRR")
        if rrr:
            inv = db.query(Invoice).filter(Invoice.rrr == rrr).first()

    if not inv:
        raise HTTPException(status_code=404, detail="Invoice not found")

    if status in ("success", "paid", "00"):
        inv.status = InvoiceStatus.paid
        db.add(inv)
        db.commit()

    return {"ok": True, "invoice_id": inv.id, "status": inv.status.value}
