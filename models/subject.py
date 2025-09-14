# models/subject.py
from sqlalchemy import Column, Integer, String
from database import Base

class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    level = Column(String(10), nullable=False)  # Junior or Senior
