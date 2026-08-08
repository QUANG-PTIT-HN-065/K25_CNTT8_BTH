from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentResponse, StudentUpdate
from services import (
    add_new_student,
    check_database,
    delete_student,
    get_all_students,
    get_student_detail,
    search_students,
    update_student
)


router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "API đang chạy!"
    }


@router.get("/health")
def health_check(
    db: Session = Depends(get_db)
):
    database_status = check_database(db)

    if database_status:
        return {
            "status": "healthy",
            "database": "connected"
        }

    return {
        "status": "unhealthy",
        "database": "disconnected"
    }


@router.post(
    "/students",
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


@router.get("/students")
def get_students(
    search: str | None = Query(default=None),
    age: int | None = Query(
        default=None,
        ge=18,
        le=60
    ),
    is_active: bool | None = None,
    page: int = Query(
        default=1,
        ge=1
    ),
    page_size: int = Query(
        default=10,
        ge=1,
        le=100
    ),
    db: Session = Depends(get_db)
):
    return get_all_students(
        db,
        search,
        age,
        is_active,
        page,
        page_size
    )


@router.get("/students/search")
def search_student(
    keyword: str = Query(
        ...,
        min_length=1
    ),
    db: Session = Depends(get_db)
):
    return search_students(
        keyword,
        db
    )


@router.get(
    "/students/{student_id}",
    response_model=StudentResponse
)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_detail(
        student_id,
        db
    )


@router.put(
    "/students/{student_id}",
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
    "/students/{student_id}",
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


@router.delete("/students/{student_id}")
def remove_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return delete_student(
        student_id,
        db
    )