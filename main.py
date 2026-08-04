from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import Student

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()

    return {
        "message": "Lấy danh sách sinh viên thành công",
        "data": students,
    }


@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên",
        )

    return {
        "message": "Lấy chi tiết sinh viên thành công",
        "data": student,
    }   