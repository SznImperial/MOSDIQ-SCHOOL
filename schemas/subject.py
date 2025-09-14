# schemas/subject.py
from pydantic import BaseModel

class SubjectCreate(BaseModel):
    name: str
    level: str  # 'Junior' or 'Senior'

class SubjectResponse(SubjectCreate):
    id: int

    model_config = {"from_attributes": True}
