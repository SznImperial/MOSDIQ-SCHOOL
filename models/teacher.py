# models/teacher.py
from sqlalchemy import Column, Integer, String
from database import Base

class Teacher(Base):
    __tablename__ = "teachers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    staff_id = Column(String(50), unique=True, index=True, nullable=False)
