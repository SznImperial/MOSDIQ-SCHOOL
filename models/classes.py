# models/class_.py
from sqlalchemy import Column, Integer, String
from database import Base

class Classes(Base):
    __tablename__ = "classes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False, unique=True)  # e.g. JS1, JS2
    level = Column(String(10), nullable=False)  # Junior or Senior
