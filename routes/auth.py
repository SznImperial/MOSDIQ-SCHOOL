from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from database import get_db
from schemas.auth import LoginSchema
from models import Admin, Teacher, Student
from utils.security import verify_password

# 🔐 Change this to a strong secret in production
SECRET_KEY = "MOSDIQENCRYPTED"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

router = APIRouter(prefix="/auth", tags=["Auth"])

# HTTPBearer dependency for token authentication
bearer_scheme = HTTPBearer()


# -----------------------
# JWT Helper Functions
# -----------------------
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    """
    Dependency to get the current user from a JWT token.
    Used in protected routes.
    """
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("id")
        role = payload.get("role")
        if not user_id or not role:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return {"id": user_id, "role": role}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")


# -----------------------
# Login Route
# -----------------------
@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    role = (data.role or "").strip().lower()

    if role == "admin":
        admin = db.query(Admin).filter(Admin.email == data.login_id).first()
        if not admin or not verify_password(data.password_or_name, admin.password):
            raise HTTPException(status_code=400, detail="Invalid admin credentials")
        user_data = {"id": admin.id, "role": "admin", "name": admin.name}

    elif role == "teacher":
        t = db.query(Teacher).filter(Teacher.staff_id == data.login_id).first()
        if not t or t.name.strip().lower() != data.password_or_name.strip().lower():
            raise HTTPException(status_code=400, detail="Invalid teacher credentials")
        user_data = {"id": t.id, "role": "teacher", "name": t.name}

    elif role == "student":
        s = db.query(Student).filter(Student.admission_no == data.login_id).first()
        if not s or s.surname.strip().lower() != data.password_or_name.strip().lower():
            raise HTTPException(status_code=400, detail="Invalid student credentials")
        user_data = {"id": s.id, "role": "student", "name": f"{s.first_name} {s.surname}"}

    else:
        raise HTTPException(status_code=400, detail="Invalid role")

    # Create JWT token
    access_token = create_access_token(data={"id": user_data["id"], "role": user_data["role"]})

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user_data  # frontend can use this info
    }


# -----------------------
# Example Protected Route
# -----------------------
@router.get("/protected")
def protected_route(user: dict = Depends(get_current_user)):
    """
    Example route that requires authentication.
    """
    return {"message": f"Hello {user['role']} {user['id']}! You are authenticated."}
