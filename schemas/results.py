# schemas/results.py
from pydantic import BaseModel

class ResultBase(BaseModel):
    student_id: int
    subject_id: int
    class_id: int        # ✅ Add this
    ca_score: float
    exam_score: float
    term: str
    session: str

class ResultCreate(ResultBase):
    pass

class ResultResponse(ResultBase):
    id: int
    total: float
    grade: str
    subject_name: str

    model_config = {"from_attributes": True}  # Pydantic v2
