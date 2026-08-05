from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Student, StudentUpdate, StudentResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.put("/students/{id}", response_model=StudentResponse)
@app.patch("/students/{id}", response_model=StudentResponse)
def update_student(
    id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db),
):
    try:
        db_student = db.query(Student).filter(Student.id == id).first()

        if db_student is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Không tìm thấy sinh viên",
            )

        check_email = (
            db.query(Student)
            .filter(Student.email == student.email, Student.id != id)
            .first()
        )

        if check_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại",
            )

        check_phone = (
            db.query(Student)
            .filter(Student.phone == student.phone, Student.id != id)
            .first()
        )

        if check_phone:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Số điện thoại đã tồn tại",
            )

        student_data = student.model_dump()

        for key, value in student_data.items():
            setattr(db_student, key, value)

        db.commit()
        db.refresh(db_student)

        return db_student

    except HTTPException:
        raise

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi cập nhật sinh viên",
        )


@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    try:
        student = db.query(Student).filter(Student.id == id).first()

        if student is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Không tìm thấy sinh viên",
            )

        db.delete(student)
        db.commit()

        return {"message": "Xóa sinh viên thành công"}

    except HTTPException:
        raise

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi xóa sinh viên",
        )
