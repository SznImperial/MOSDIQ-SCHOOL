# routes/admins.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import Admin
from schemas.admin import AdminCreate, AdminResponse
from utils.security import hash_password, verify_password
from routes.auth import get_current_user

router = APIRouter(prefix="/admins", tags=["Admins"])

# -------------------
# Create a new admin (protected)
# -------------------
@router.post("/", response_model=AdminResponse)
def create_admin(
    payload: AdminCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # JWT protected
):
    # Only allow admins to create other admins
    if current_user["role"] != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admins only")

    hashed = hash_password(payload.password)
    a = Admin(name=payload.name, email=payload.email, password=hashed)
    db.add(a)
    db.commit()
    db.refresh(a)
    return a

# -------------------
# List all admins (protected)
# -------------------
@router.get("/", response_model=list[AdminResponse])
def list_admins(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # JWT protected
):
    # Only allow admins to view admins
    if current_user["role"] != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admins only")

    return db.query(Admin).all()

# -------------------
# Get current admin info
# -------------------
@router.get("/me", response_model=AdminResponse)
def read_current_admin(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # JWT protected
):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admins only")

    admin = db.query(Admin).filter(Admin.id == current_user["id"]).first()
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found")
    return admin
