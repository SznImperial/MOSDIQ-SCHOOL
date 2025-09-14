# models/__init__.py
from .admin import Admin
from .classes import Classes  # class_.py used to avoid keyword conflicts
from .fee import Fee
from .invoice import Invoice, InvoiceStatus
from .notice import Notice, NoticeType
from .result import Result
from .student import Student
from .subject import Subject
from .teacher import Teacher
from .student_subject import StudentSubject
from .teacher_subject import TeacherSubject

