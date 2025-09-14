# schemas/classes.py
from pydantic import BaseModel

class ClassCreate(BaseModel):
    name: str
    level: str  # 'Junior' or 'Senior'

class ClassResponse(ClassCreate):
    id: int

    model_config = {"from_attributes": True}
