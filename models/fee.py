# models/fee.py
from sqlalchemy import Column, Integer, ForeignKey, String, Numeric
from database import Base

class Fee(Base):
    __tablename__ = "fees"
    id = Column(Integer, primary_key=True, index=True)
    class_id = Column(Integer, ForeignKey("classes.id"), nullable=False)
    term = Column(String(50), nullable=False)
    amount = Column(Numeric(10,2), nullable=False)
