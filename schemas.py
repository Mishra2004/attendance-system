from pydantic import BaseModel
from datetime import date

# Student create schema
class StudentCreate(BaseModel):
    name: str
    roll_no: str

# Attendance create schema
class AttendanceCreate(BaseModel):
    student_id: int
    date: date
    status: str
