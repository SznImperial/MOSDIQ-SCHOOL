from pydantic import BaseModel

class LoginSchema(BaseModel):
    role: str              # "admin", "teacher", or "student"
    login_id: str          # email / staff_id / admission_no
    password_or_name: str  # password for admin, name for teacher, surname for students
