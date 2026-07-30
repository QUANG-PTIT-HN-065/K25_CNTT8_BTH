from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    major: str


students = {
    1: {
        "name": "Nguyễn Văn A",
        "age": 20,
        "major": "CNTT",
    },
    2: {
        "name": "Trần Thị B",
        "age": 21,
        "major": "Kế toán",
    },
    3: {
        "name": "Lê Văn C",
        "age": 19,
        "major": "CNTT",
    },
    4: {
        "name": "Phạm Thị D",
        "age": 22,
        "major": "Marketing",
    },
    5: {
        "name": "Hoàng Văn E",
        "age": 18,
        "major": "Điện tử",
    },
}


# API 1: Trang chủ
@app.get("/")
def home():
    return {
        "message": "Welcome to Student API"
    }


# API 2: Lấy tất cả sinh viên
@app.get("/students")
def get_students():
    result = []

    for student_id, student in students.items():
        data = {"id": student_id}
        data.update(student)
        result.append(data)

    return {
        "message": "Lấy danh sách sinh viên thành công",
        "data": result,
    }


# API 3: Lấy chi tiết sinh viên
@app.get("/students/{id}")
def get_student(id: int):
    if id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên",
        )

    data = {"id": id}
    data.update(students[id])

    return {
        "message": "Lấy sinh viên thành công",
        "data": data,
    }


# API 4: Tìm kiếm sinh viên theo tên (không phân biệt hoa thường)
@app.get("/students/search")
def search_student(name: str):
    result = []

    for student_id, student in students.items():
        if name.lower() in student["name"].lower():
            data = {"id": student_id}
            data.update(student)
            result.append(data)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên",
        )

    return {
        "message": "Tìm kiếm sinh viên thành công",
        "data": result,
    }


# API 5: Lọc sinh viên theo tuổi <= max_age
@app.get("/students/filter")
def filter_student(max_age: int):
    result = []

    for student_id, student in students.items():
        if student["age"] <= max_age:
            data = {"id": student_id}
            data.update(student)
            result.append(data)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sinh viên phù hợp",
        )

    return {
        "message": "Lọc sinh viên thành công",
        "data": result,
    }