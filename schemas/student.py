# schemas/student.py
from pydantic import BaseModel

class StudentCreate(BaseModel):
    first_name: str
    surname: str
    admission_no: str
    class_id: int

class StudentResponse(StudentCreate):
    id: int

    model_config = {"from_attributes": True}
