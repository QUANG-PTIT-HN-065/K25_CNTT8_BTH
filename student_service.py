from validators import *


class StudentService:
    def __init__(self):
        self.students = {}
        self.next_id = 1

    def add_student(self):
        name = input("Nhập họ tên: ").strip()

        if not validate_name(name):
            print("Tên không hợp lệ!")
            return

        email = input("Nhập email: ").strip()

        if not validate_email(email):
            print("Email không hợp lệ!")
            return

        for student in self.students.values():
            if student["email"] == email:
                print("Email đã tồn tại!")
                return

        try:
            age = int(input("Nhập tuổi: "))
        except ValueError:
            print("Tuổi phải là số!")
            return

        if not validate_age(age):
            print("Tuổi không hợp lệ!")
            return

        self.students[self.next_id] = {
            "name": name,
            "email": email,
            "age": age
        }

        print(f"Thêm sinh viên thành công.")

        self.next_id += 1

    def show_students(self):
        if not self.students:
            print("Danh sách rỗng.")
            return

        print("\n===== DANH SÁCH SINH VIÊN =====")

        for student_id, student in self.students.items():
            print("--------------------------")
            print("ID:", student_id)
            print("Tên:", student["name"])
            print("Email:", student["email"])
            print("Tuổi:", student["age"])

    def find_by_id(self):
        try:
            student_id = int(input("Nhập ID cần tìm: "))
        except ValueError:
            print("ID không hợp lệ!")
            return

        student = self.students.get(student_id)

        if student:
            print("--------------------------")
            print("ID:", student_id)
            print("Tên:", student["name"])
            print("Email:", student["email"])
            print("Tuổi:", student["age"])
        else:
            print("Không tìm thấy sinh viên.")

    def filter_by_age(self):
        try:
            age = int(input("Nhập tuổi cần lọc: "))
        except ValueError:
            print("Tuổi không hợp lệ!")
            return

        found = False

        for student_id, student in self.students.items():
            if student["age"] == age:
                found = True
                print("--------------------------")
                print("ID:", student_id)
                print("Tên:", student["name"])
                print("Email:", student["email"])
                print("Tuổi:", student["age"])

        if not found:
            print("Không có sinh viên nào.")

    def delete_student(self):
        try:
            student_id = int(input("Nhập ID cần xóa: "))
        except ValueError:
            print("ID không hợp lệ!")
            return

        if student_id in self.students:
            del self.students[student_id]
            print("Xóa thành công.")
        else:
            print("Không tìm thấy sinh viên.")