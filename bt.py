student_list = [
    {
        "student_id": "SV001",
        "student_name": "Nguyen Van A",
        "math_score": 8.5,
        "physics_score": 7.0,
        "chemistry_score": 9.0,
        "average_score": 8.17,
        "classification": "Gioi"
    }
]

while True:
    choice = input("""
===== HE THONG QUAN LY SINH VIEN =====
1. Hien thi danh sach sinh vien
2. Them sinh vien moi
3. Cap nhat thong tin sinh vien
4. Xoa sinh vien
5. Tim kiem sinh vien
6. Sap xep danh sach sinh vien
7. Thong ke hoc luc
8. Liet ke sinh vien diem cao nhat / thap nhat
9. Phan loai hoc luc
10. Thoat chuong trinh

Nhap lua chon cua ban: """)

    if not choice.isdigit():
        print("Lua chon khong hop le!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            if student_list == []:
                print("Danh sach sinh vien hien dang trong!")
                continue

            print("\nDANH SACH SINH VIEN")

            for index, student in enumerate(student_list, 1):

                print(
                    f"{index}. "
                    f"Ma SV: {student['student_id']} | "
                    f"Ten: {student['student_name']} | "
                    f"Toan: {student['math_score']} | "
                    f"Ly: {student['physics_score']} | "
                    f"Hoa: {student['chemistry_score']} | "
                    f"DTB: {student['average_score']} | "
                    f"Xep loai: {student['classification']}"
                )

        case 2:
            input_student_id = input(
                "Nhap ma sinh vien: "
            ).strip().upper()

            for student in student_list:
                if student["student_id"] == input_student_id:
                    print("Ma sinh vien da ton tai!")
                    break
            else:
                input_student_name = input(
                    "Nhap ten sinh vien: "
                )
                input_math_score = input(
                    "Nhap diem Toan: "
                )
                input_physics_score = input(
                    "Nhap diem Ly: "
                )
                input_chemistry_score = input(
                    "Nhap diem Hoa: "
                )
                if (
                    not input_math_score.replace(".", "", 1).isdigit()
                    or not input_physics_score.replace(".", "", 1).isdigit()
                    or not input_chemistry_score.replace(".", "", 1).isdigit()
                ):
                    print("Diem phai la so!")
                    continue
                input_math_score = float(input_math_score)
                input_physics_score = float(input_physics_score)
                input_chemistry_score = float(input_chemistry_score)
                if (
                    input_math_score < 0 or input_math_score > 10
                    or input_physics_score < 0 or input_physics_score > 10
                    or input_chemistry_score < 0 or input_chemistry_score > 10
                ):
                    print("Diem phai nam trong khoang 0 den 10!")
                    continue
                average_score = round(
                    (
                        input_math_score
                        + input_physics_score
                        + input_chemistry_score
                    ) / 3,
                    2
                )
                if average_score < 5:
                    classification = "Yeu"

                elif average_score < 7:
                    classification = "Trung Binh"

                elif average_score < 8:
                    classification = "Kha"

                else:
                    classification = "Gioi"

                student_list.append({
                    "student_id": input_student_id,
                    "student_name": input_student_name,
                    "math_score": input_math_score,
                    "physics_score": input_physics_score,
                    "chemistry_score": input_chemistry_score,
                    "average_score": average_score,
                    "classification": classification
                })
                print("Them sinh vien thanh cong!")
        case 3:
            input_student_id = input(
                "Nhap ma sinh vien can cap nhat: "
            ).strip().upper()

            for student in student_list:
                if student["student_id"] == input_student_id:
                    new_math_score = float(input("Nhap diem Toan moi: "))
                    new_physics_score = float(input("Nhap diem Ly moi: "))
                    new_chemistry_score = float(input("Nhap diem Hoa moi: "))
                    average_score = round(
                        (
                            new_math_score
                            + new_physics_score
                            + new_chemistry_score
                        ) / 3,
                        2
                    )
                    if average_score < 5:
                        classification = "Yeu"
                    elif average_score < 7:
                        classification = "Trung Binh"
                    elif average_score < 8:
                        classification = "Kha"
                    else:
                        classification = "Gioi"
                    student["math_score"] = new_math_score
                    student["physics_score"] = new_physics_score
                    student["chemistry_score"] = new_chemistry_score
                    student["average_score"] = average_score
                    student["classification"] = classification
                    print("Cap nhat sinh vien thanh cong!")
                    break
            else:
                print("Khong tim thay sinh vien!")
        case 4:
            input_student_id = input(
                "Nhap ma sinh vien can xoa: "
            ).strip().upper()

            for index, student in enumerate(student_list):
                if student["student_id"] == input_student_id:
                    confirm = input("Ban co chac chan muon xoa? (Y/N): ").upper()
                    if confirm == "Y":
                        del student_list[index]
                        print("Xoa sinh vien thanh cong!")
                    else:
                        print("Da huy thao tac xoa!")
                    break
            else:
                print("Khong tim thay sinh vien!")
        case 5:
            keyword = input(
                "Nhap ma sinh vien hoac ten sinh vien: "
            ).lower()
            found = False
            for student in student_list:
                if (
                    keyword in student["student_id"].lower()
                    or keyword in student["student_name"].lower()
                ):
                    print(student)
                    found = True
            if found == False:
                print("Khong tim thay sinh vien!")

        case 6:
            sort_choice = input("""
1. Sap xep theo diem trung binh giam dan
2. Sap xep theo ten tang dan

Nhap lua chon: """)
            if sort_choice == "1":
                student_list.sort(
                    key=lambda student:
                    student["average_score"],
                    reverse=True
                )
                print("Sap xep thanh cong!")
            elif sort_choice == "2":
                student_list.sort(
                    key=lambda student:
                    student["student_name"]
                )
                print("Sap xep thanh cong!")
            else:
                print("Lua chon khong hop le!")
        case 7:
            excellent_count = 0
            good_count = 0
            average_count = 0
            weak_count = 0
            for student in student_list:
                if student["classification"] == "Gioi":
                    excellent_count += 1
                elif student["classification"] == "Kha":
                    good_count += 1
                elif student["classification"] == "Trung Binh":
                    average_count += 1
                else:
                    weak_count += 1
            print("\nTHONG KE HOC LUC")
            print("So sinh vien Gioi:", excellent_count)
            print("So sinh vien Kha:", good_count)
            print("So sinh vien Trung Binh:", average_count)
            print("So sinh vien Yeu:", weak_count)
        case 8:
            if student_list == []:
                print("Danh sach sinh vien rong!")
                continue
            top_student = max(
                student_list,
                key=lambda student:
                student["average_score"]
            )
            bottom_student = min(
                student_list,
                key=lambda student:
                student["average_score"]
            )
            print("\nSINH VIEN CO DIEM TRUNG BINH CAO NHAT")
            print(top_student)
            print("\nSINH VIEN CO DIEM TRUNG BINH THAP NHAT")
            print(bottom_student)
        case 9:
            print("\nDANH SACH XEP LOAI HOC LUC")
            for student in student_list:
                print(
                    f"Ma SV: {student['student_id']} | "
                    f"Ten: {student['student_name']} | "
                    f"Xep loai: {student['classification']}"
                )
        case 10:
            print("Da thoat chuong trinh!")
            break
        case _:
            print("Lua chon khong hop le!")