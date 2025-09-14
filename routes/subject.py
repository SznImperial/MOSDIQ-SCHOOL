# routes/subjects.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Subject
from schemas.subject import SubjectCreate, SubjectResponse
from routes.auth import get_current_user  # ✅ for JWT-based auth

router = APIRouter(prefix="/subjects", tags=["Subjects"])


@router.get("/", response_model=List[SubjectResponse])
def list_subjects(
    db: Session = Depends(get_db),
    _: dict = Depends(get_current_user)  # ✅ enforce login but don't warn
):
    return db.query(Subject).all()


@router.post("/", response_model=SubjectResponse)
def create_subject(
    payload: SubjectCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # ✅ we actually use it here
):
    # ✅ Restrict subject creation to admins
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to create subjects")

    s = Subject(**payload.model_dump())
    db.add(s)
    db.commit()
    db.refresh(s)
    return s
