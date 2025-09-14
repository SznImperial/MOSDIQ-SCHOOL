# schemas/fee.py
from pydantic import BaseModel

class FeeCreate(BaseModel):
    class_id: int
    term: str
    amount: float

class FeeResponse(FeeCreate):
    id: int

    model_config = {"from_attributes": True}
