# routes/students.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Student
from schemas.student import StudentCreate, StudentResponse
from routes.auth import get_current_user  # ✅ import JWT auth

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/", response_model=List[StudentResponse])
def list_students(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    # Only admins and teachers can list all students
    if current_user["role"] not in ["admin", "teacher"]:
        raise HTTPException(status_code=403, detail="Not authorized to list all students")

    return db.query(Student).all()


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    s = db.query(Student).filter(Student.id == student_id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Student not found")

    # Students can only view their own profile
    if current_user["role"] == "student" and current_user["id"] != s.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this student")

    return s


@router.post("/", response_model=StudentResponse)
def create_student(
    payload: StudentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    # Only admins can create students
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to create students")

    s = Student(**payload.model_dump())  # ✅ updated for Pydantic v2
    db.add(s)
    db.commit()
    db.refresh(s)
    return s
