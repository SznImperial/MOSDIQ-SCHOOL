from sqlalchemy import Column, Integer, ForeignKey, Numeric, String
from database import Base

class Result(Base):
    __tablename__ = "results"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    class_id = Column(Integer, ForeignKey("classes.id"), nullable=False)  # ✅ Add this
    ca_score = Column(Numeric(5,2), nullable=False)
    exam_score = Column(Numeric(5,2), nullable=False)
    term = Column(String(50), nullable=False)
    session = Column(String(20), nullable=False)
