# routes/teachers.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Teacher
from schemas.teacher import TeacherCreate, TeacherResponse
from routes.auth import get_current_user  # ✅ JWT auth

router = APIRouter(prefix="/teachers", tags=["Teachers"])


@router.get("/", response_model=List[TeacherResponse])
def list_teachers(
    db: Session = Depends(get_db),
    _: dict = Depends(get_current_user)  # ✅ any logged-in user can view teachers
):
    return db.query(Teacher).all()


@router.post("/", response_model=TeacherResponse)
def create_teacher(
    payload: TeacherCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # ✅ enforce admin-only
):
    # ✅ Only admins can create new teachers
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to create teachers")

    t = Teacher(**payload.model_dump())
    db.add(t)
    db.commit()
    db.refresh(t)
    return t
