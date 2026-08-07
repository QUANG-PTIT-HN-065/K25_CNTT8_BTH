from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Student
from schemas import StudentCreate, StudentUpdate


def get_all_students(db: Session):
    return db.query(Student).all()


def get_student_detail(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy sinh viên"
        )

    return student


def check_duplicate(email: str, phone: str, db: Session, student_id: int | None = None):
    email_query = db.query(Student).filter(Student.email == email)

    phone_query = db.query(Student).filter(Student.phone == phone)

    if student_id is not None:
        email_query = email_query.filter(Student.id != student_id)

        phone_query = phone_query.filter(Student.id != student_id)

    if email_query.first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email đã tồn tại"
        )

    if phone_query.first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Số điện thoại đã tồn tại"
        )


def add_new_student(student: StudentCreate, db: Session):
    try:
        check_duplicate(student.email, student.phone, db)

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

    except HTTPException:
        raise

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi thêm sinh viên",
        )


def update_student(student_id: int, student: StudentUpdate, db: Session):
    try:
        db_student = get_student_detail(student_id, db)

        check_duplicate(student.email, student.phone, db, student_id)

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


def delete_student(student_id: int, db: Session):
    try:
        student = get_student_detail(student_id, db)

        db.delete(student)
        db.commit()

        return {
            "message": "Xóa sinh viên thành công",
            "data": {
                "id": student.id,
                "full_name": student.full_name,
                "email": student.email,
                "phone": student.phone,
            },
        }

    except HTTPException:
        raise

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi xóa sinh viên",
        )
