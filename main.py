from fastapi import FastAPI, Depends, HTTPException, status
from models import *
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import Student

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_student(student: StudentCreate, db: Session = Depends(get_db)):

    check_email = db.query(Student).filter(Student.email == student.email).first()

    if check_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã tồn tại",
        )

    check_phone = db.query(Student).filter(Student.phone == student.phone).first()

    if check_phone:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Số điện thoại đã tồn tại",
        )

    new_student = Student(
        full_name=student.full_name,
        email=student.email,
        password=student.password,
        phone=student.phone,
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


@app.get("/students", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()


@app.get("/students/{id}", response_model=StudentResponse)
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên",
        )

    return student
