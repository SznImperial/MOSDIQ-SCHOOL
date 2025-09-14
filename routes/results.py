# routes/results.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Result, Student, Subject
from schemas.results import ResultCreate, ResultResponse
from routes.auth import get_current_user  # ✅ import JWT user check

router = APIRouter(prefix="/results", tags=["Results"])


# -----------------------
# Helper Functions
# -----------------------
def calculate_grade(total: int) -> str:
    if total >= 70:
        return "A"
    elif total >= 60:
        return "B"
    elif total >= 50:
        return "C"
    elif total >= 45:
        return "D"
    elif total >= 40:
        return "E"
    return "F"


def format_result(r: Result, db: Session) -> ResultResponse:
    subject = db.query(Subject).filter(Subject.id == r.subject_id).first()
    total = int(r.ca_score) + int(r.exam_score)
    return ResultResponse(
        id=r.id,
        student_id=r.student_id,
        subject_id=r.subject_id,
        class_id=r.class_id,
        ca_score=int(r.ca_score),
        exam_score=int(r.exam_score),
        term=r.term,
        session=r.session,
        total=total,
        grade=calculate_grade(total),
        subject_name=subject.name if subject else "Unknown"
    )


# -----------------------
# List all results
# -----------------------
@router.get("/", response_model=List[ResultResponse])
def list_results(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["role"] == "student":
        results = db.query(Result).filter(Result.student_id == current_user["id"]).all()
    else:
        results = db.query(Result).all()

    return [format_result(r, db) for r in results]


# -----------------------
# Create a new result
# -----------------------
@router.post("/", response_model=ResultResponse)
def create_result(
    payload: ResultCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["role"] not in ["admin", "teacher"]:
        raise HTTPException(status_code=403, detail="Not authorized to create results")

    student = db.query(Student).filter(Student.id == payload.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    subject = db.query(Subject).filter(Subject.id == payload.subject_id).first()
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")

    if not (0 <= payload.ca_score <= 40):
        raise HTTPException(status_code=400, detail="CA score must be between 0 and 40")
    if not (0 <= payload.exam_score <= 60):
        raise HTTPException(status_code=400, detail="Exam score must be between 0 and 60")

    existing = db.query(Result).filter(
        Result.student_id == payload.student_id,
        Result.subject_id == payload.subject_id,
        Result.term == payload.term,
        Result.session == payload.session
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Result already exists for this student, subject, term, and session")

    r = Result(
        student_id=payload.student_id,
        subject_id=payload.subject_id,
        class_id=payload.class_id,      # ✅ required field
        ca_score=int(payload.ca_score),
        exam_score=int(payload.exam_score),
        term=payload.term,
        session=payload.session
    )
    db.add(r)
    db.commit()
    db.refresh(r)

    return format_result(r, db)


# -----------------------
# Get results by student admission number
# -----------------------
@router.get("/student/admission/{admission_no}", response_model=List[ResultResponse])
def get_results_by_admission(
    admission_no: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    student = db.query(Student).filter(Student.admission_no == admission_no).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    if current_user["role"] == "student" and current_user["id"] != student.id:
        raise HTTPException(status_code=403, detail="Not authorized to view other students' results")

    results = db.query(Result).filter(Result.student_id == student.id).all()
    if not results:
        raise HTTPException(status_code=404, detail="No results found for this student")

    return [format_result(r, db) for r in results]
