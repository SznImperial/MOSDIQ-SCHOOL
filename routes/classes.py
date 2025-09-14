# routes/classes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Classes  # ✅ use class name, uppercase
from schemas.classes import ClassCreate, ClassResponse
from routes.auth import get_current_user  # ✅ JWT auth

router = APIRouter(prefix="/classes", tags=["Classes"])


@router.get("/", response_model=List[ClassResponse])
def list_classes(
    db: Session = Depends(get_db),
    _: dict = Depends(get_current_user)  # ✅ any logged-in user
):
    return db.query(Classes).all()


@router.post("/", response_model=ClassResponse)
def create_class(
    payload: ClassCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # ✅ enforce admin-only
):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to create classes")

    c = Classes(**payload.model_dump())
    db.add(c)
    db.commit()
    db.refresh(c)
    return c
