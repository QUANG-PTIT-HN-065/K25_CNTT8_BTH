from student_service import StudentService


service = StudentService()

while True:
    print("\n========== QUẢN LÝ SINH VIÊN ==========")
    print("1. Thêm sinh viên")
    print("2. Hiển thị danh sách")
    print("3. Tìm sinh viên theo mã")
    print("4. Lọc sinh viên theo tuổi")
    print("0. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        service.add_student()

    elif choice == "2":
        service.show_students()

    elif choice == "3":
        service.find_by_id()

    elif choice == "4":
        service.filter_by_age()

    elif choice == "0":
        print("Đã thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")