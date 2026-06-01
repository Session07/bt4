registration_count = int(input("Nhập số lượng phiếu đăng ký: "))

if(registration_count <= 0):
    print("Số lượng phiếu đăng ký không hợp lệ!")
    print("KẾT THÚC CHƯƠNG TRÌNH!")
else:
    for i in range(1, registration_count + 1):
        print(f"Phiếu đăng ký {i}")

        registration = input("Nhập thông tin (Họ tên | Khóa học | Mã học viên | Email): ")

        information = registration.split("|")

        if len(information) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = information[0].strip().title()
        course_name = information[1].strip().title()
        student_code = information[2].strip().upper()
        email = information[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirmation_code = (student_code + "_" +course_name.upper().replace(" ", "-"))

        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirmation_code)