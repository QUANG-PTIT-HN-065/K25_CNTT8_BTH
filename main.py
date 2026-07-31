from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()


class Student(BaseModel):
    student_code: str = Field(..., min_length=1)
    full_name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., ge=18, le=60)
    is_active: bool


students = {
    1: {
        "student_code": "SV001",
        "full_name": "Nguyễn Văn A",
        "email": "a@gmail.com",
        "age": 20,
        "is_active": True,
    },
    2: {
        "student_code": "SV002",
        "full_name": "Trần Thị B",
        "email": "b@gmail.com",
        "age": 21,
        "is_active": True,
    },
}

next_id = 3


@app.post("/students")
def add_student(student: Student):
    global next_id

    for item in students.values():
        if item["student_code"] == student.student_code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Mã sinh viên đã tồn tại",
            )

        if item["email"] == student.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại",
            )

    student_data = student.model_dump()

    students[next_id] = student_data

    data = {"id": next_id}
    data.update(student_data)

    next_id += 1

    return {
        "message": "Thêm sinh viên thành công",
        "data": data,
    }
