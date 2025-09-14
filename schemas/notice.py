# schemas/notice.py
from pydantic import BaseModel
from datetime import datetime
from enum import Enum

class NoticeType(str, Enum):
    general = "general"
    holiday = "holiday"
    excursion = "excursion"

class NoticeCreate(BaseModel):
    title: str
    body: str
    type: NoticeType
    published_at: datetime

class NoticeResponse(NoticeCreate):
    id: int

    model_config = {"from_attributes": True}
