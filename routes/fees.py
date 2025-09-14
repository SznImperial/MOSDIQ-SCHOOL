# routes/fees.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Fee, Student, Invoice
from schemas.fee import FeeCreate, FeeResponse
from datetime import date

router = APIRouter(prefix="/fees", tags=["Fees"])

def due_date_for_term(term: str):
    return date.today()

@router.get("/", response_model=List[FeeResponse])
def list_fees(db: Session = Depends(get_db)):
    return db.query(Fee).all()

@router.post("/", response_model=FeeResponse)
def create_fee(payload: FeeCreate, db: Session = Depends(get_db)):
    fee = Fee(**payload.model_dump())
    db.add(fee)
    db.commit()
    db.refresh(fee)

    # auto-create invoices
    students = db.query(Student).filter(Student.class_id == fee.class_id).all()
    for s in students:
        inv = Invoice(student_id=s.id, fee_id=fee.id, status="pending", due_date=due_date_for_term(fee.term))
        db.add(inv)
    db.commit()
    return fee
