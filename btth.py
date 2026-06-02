grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV'} | {'Tên Học Sinh'} | {'Điểm Toán'} | {'Điểm Anh'} | {'ĐTB'}")
    for student in book:
        math = student["info"][0]
        english = student["info"][1]
        dtb = (math + english) / 2
        print(f"{student['id']} | {student['name']} | {math} | {english} | {dtb}")

def add_student(book):
    print("\n--- THÊM HỒ SƠ HỌC SINH MỚI ---")
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip().upper()
        
        is_duplicate = False
        for student in book:
            if student["id"] == student_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    name = input("Nhập tên học sinh: ")
    math_score = float(input("Nhập điểm Toán: "))
    english_score = float(input("Nhập điểm Anh: "))

    new_student = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")

def update_scores(book):
    print("\n--- CẬP NHẬT ĐIỂM SỐ ---")
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()
    
    found_student = None
    for student in book:
        if student["id"] == student_id:
            found_student = student
            break

    if found_student != None:
        new_math = float(input("Nhập điểm Toán mới: "))
        new_english = float(input("Nhập điểm Anh mới: "))
        found_student["info"] = (new_math, new_english)
        print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
    else:
        print("Lỗi: Không tìm thấy mã học sinh!")

def delete_student(book):
    print("\n--- XÓA HỒ SƠ HỌC SINH ---")
    student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()
    
    found_idx = -1
    for i in range(len(book)):
        if book[i]["id"] == student_id:
            found_idx = i
            break

    if found_idx != -1:
        book.pop(found_idx)
        print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
    else:
        print("Lỗi: Không tìm thấy mã học sinh!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_grades(grade_book)
            case "2":
                add_student(grade_book)
            case "3":
                update_scores(grade_book)
            case "4":
                delete_student(grade_book)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("[Lỗi]: Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()