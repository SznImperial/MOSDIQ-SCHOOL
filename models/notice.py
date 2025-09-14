# models/notice.py
import enum
from sqlalchemy import Column, Integer, String, Text, Enum, DateTime
from database import Base

class NoticeType(enum.Enum):
    general = "general"
    holiday = "holiday"
    excursion = "excursion"

class Notice(Base):
    __tablename__ = "notices"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    type = Column(Enum(NoticeType), nullable=False)
    published_at = Column(DateTime, nullable=False)
