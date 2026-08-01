from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()


class Student(BaseModel):
    student_code: str = Field(..., min_length=1)
    full_name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., ge=18, le=60)
    is_active: bool


students = [
    {
        "id": 1,
        "student_code": "SV001",
        "full_name": "Nguyễn Văn A",
        "email": "a@gmail.com",
        "age": 20,
        "is_active": True,
    },
    {
        "id": 2,
        "student_code": "SV002",
        "full_name": "Trần Thị B",
        "email": "b@gmail.com",
        "age": 21,
        "is_active": True,
    },
]

next_id = 3


# API 1: Thêm sinh viên
@app.post("/students")
def add_student(student: Student):
    global next_id

    for item in students:
        if item["email"] == student.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại",
            )

    student_data = student.model_dump()
    student_data["id"] = next_id
    students.append(student_data)

    next_id += 1

    return {
        "message": "Thêm sinh viên thành công",
        "data": student_data,
    }


# API 2: Lấy danh sách sinh viên
@app.get("/students")
def get_students():
    return {
        "message": "Lấy danh sách sinh viên thành công",
        "data": students,
    }


# API 3: Lấy chi tiết sinh viên
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return {
                "message": "Lấy chi tiết sinh viên thành công",
                "data": student,
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Không tìm thấy sinh viên",
    )


# API 4: Cập nhật
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    for i in range(len(students)):
        if students[i]["id"] == student_id:

            for item in students:
                if item["id"] != student_id and item["email"] == student.email:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Email đã tồn tại",
                    )

            data = student.model_dump()
            data["id"] = student_id
            students[i] = data

            return {
                "message": "Cập nhật sinh viên thành công",
                "data": data,
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Không tìm thấy sinh viên",
    )


# API 5: Cập nhật trạng thái sinh viên
@app.patch("/students/{student_id}")
def patch_student(student_id: int, is_active: bool):
    for student in students:
        if student["id"] == student_id:
            student["is_active"] = is_active

            return {
                "message": "Cập nhật trạng thái thành công",
                "data": student,
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Không tìm thấy sinh viên",
    )


# API 6: Xóa sinh viên
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return {
                "message": "Xóa sinh viên thành công",
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Không tìm thấy sinh viên",
    )
