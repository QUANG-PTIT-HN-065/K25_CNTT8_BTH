from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import (
    StudentCreate,
    StudentUpdate,
    StudentResponse
)

from services import (
    get_all_students,
    get_student_detail,
    add_new_student,
    update_student,
    delete_student
)


router = APIRouter(
    prefix="/students",
    tags=["Student"]
)


@router.get("")
def get_students(
    db: Session = Depends(get_db)
):
    return {
        "message": "Lấy danh sách sinh viên thành công",
        "data": get_all_students(db)
    }


@router.get("/{student_id}")
def get_student_by_id(
    student_id: int,
    db: Session = Depends(get_db)
):
    return {
        "message": "Tìm thấy sinh viên thành công",
        "data": get_student_detail(
            student_id,
            db
        )
    }


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def add_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return add_new_student(
        student,
        db
    )


@router.put(
    "/{student_id}",
    response_model=StudentResponse
)
def put_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    return update_student(
        student_id,
        student,
        db
    )


@router.patch(
    "/{student_id}",
    response_model=StudentResponse
)
def patch_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    return update_student(
        student_id,
        student,
        db
    )


@router.delete("/{student_id}")
def delete_student_by_id(
    student_id: int,
    db: Session = Depends(get_db)
):
    return delete_student(
        student_id,
        db
    )