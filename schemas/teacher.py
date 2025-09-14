# schemas/teacher.py
from pydantic import BaseModel

class TeacherCreate(BaseModel):
    name: str
    staff_id: str

class TeacherResponse(TeacherCreate):
    id: int

    model_config = {"from_attributes": True}
