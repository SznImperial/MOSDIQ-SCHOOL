# routes/notices.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Notice
from schemas.notice import NoticeCreate, NoticeResponse
from routes.auth import get_current_user  # ✅ import JWT auth

router = APIRouter(prefix="/notices", tags=["Notices"])


@router.get("/", response_model=List[NoticeResponse])
def list_notices(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)   # ✅ require token
):
    # Students, teachers, and admins can all see notices
    return db.query(Notice).order_by(Notice.published_at.desc()).all()


@router.post("/", response_model=NoticeResponse)
def create_notice(
    payload: NoticeCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)   # ✅ require token
):
    # Only admins or teachers can create notices
    if current_user["role"] not in ["admin", "teacher"]:
        raise HTTPException(status_code=403, detail="Not authorized to create notices")

    n = Notice(**payload.model_dump())
    db.add(n)
    db.commit()
    db.refresh(n)
    return n
