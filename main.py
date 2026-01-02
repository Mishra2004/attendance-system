from fastapi import FastAPI, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import datetime, date

from database import engine, SessionLocal
import models

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Attendance System")

# Static & templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ================= ROOT → LOGIN PAGE =================

@app.get("/", response_class=HTMLResponse)
def root(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )

# ================= LOGIN =================

@app.post("/login")
def login(
    request: Request,
    user_id: str = Form(...),
    password: str = Form(...)
):
    # Demo credentials
    if user_id == "admin" and password == "admin123":
        return RedirectResponse("/dashboard", status_code=303)

    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "error": "Invalid User ID or Password"
        }
    )

# ================= DASHBOARD =================

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    students = db.query(models.Student).all()
    attendance = db.query(models.Attendance).all()
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "students": students,
            "attendance": attendance
        }
    )

# ================= STUDENT =================

@app.post("/add-student")
def add_student(
    name: str = Form(...),
    roll_no: str = Form(...),
    db: Session = Depends(get_db)
):
    student = models.Student(name=name, roll_no=roll_no)
    db.add(student)
    db.commit()
    return RedirectResponse("/dashboard", status_code=303)

@app.post("/delete-student/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db.query(models.Attendance).filter(
        models.Attendance.student_id == student_id
    ).delete()
    db.query(models.Student).filter(
        models.Student.id == student_id
    ).delete()
    db.commit()
    return RedirectResponse("/dashboard", status_code=303)

# ================= ATTENDANCE =================

@app.post("/add-attendance")
def add_attendance(
    student_id: int = Form(...),
    date: str = Form(...),
    status: str = Form(...),
    db: Session = Depends(get_db)
):
    attendance_date = datetime.strptime(date, "%Y-%m-%d").date()

    record = models.Attendance(
        student_id=student_id,
        date=attendance_date,
        status=status
    )
    db.add(record)
    db.commit()
    return RedirectResponse("/dashboard", status_code=303)

@app.post("/delete-attendance/{attendance_id}")
def delete_attendance(attendance_id: int, db: Session = Depends(get_db)):
    db.query(models.Attendance).filter(
        models.Attendance.id == attendance_id
    ).delete()
    db.commit()
    return RedirectResponse("/dashboard", status_code=303)

# ================= MONTHLY REPORT =================

@app.get("/report/{year}/{month}", response_class=HTMLResponse)
def monthly_report(
    year: int,
    month: int,
    request: Request,
    db: Session = Depends(get_db)
):
    start_date = date(year, month, 1)

    if month == 12:
        end_date = date(year + 1, 1, 1)
    else:
        end_date = date(year, month + 1, 1)

    records = db.query(models.Attendance).filter(
        models.Attendance.date >= start_date,
        models.Attendance.date < end_date
    ).all()

    return templates.TemplateResponse(
        "report.html",
        {
            "request": request,
            "records": records,
            "year": year,
            "month": month
        }
    )
