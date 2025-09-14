    ## models/invoice.py
import enum
from sqlalchemy import Column, Integer, ForeignKey, Enum, Date, String
from database import Base

class InvoiceStatus(enum.Enum):
    pending = "pending"
    paid = "paid"

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    fee_id = Column(Integer, ForeignKey("fees.id"), nullable=False)
    status = Column(Enum(InvoiceStatus), nullable=False, default=InvoiceStatus.pending)
    due_date = Column(Date, nullable=False)
    rrr = Column(String(100), nullable=True)
