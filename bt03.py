print("===== HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ =====")

for employee_number in range(1, 4):

    print("\n----------------------------------")
    print("Đang nhập thông tin nhân viên số", employee_number)
    print("----------------------------------")

    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    employee_id = employee_id.strip()
    full_name = full_name.strip()
    department = department.strip()

    if employee_id == "" or full_name == "":

        print("\n LỖI: Mã nhân viên và Họ tên không được để trống!")
        print(" Hồ sơ không hợp lệ. Không thể tạo phiếu nhân sự.")

        continue

    print("\n========== HỒ SƠ NHÂN SỰ ==========")
    print("Mã nhân viên :", employee_id)
    print("Họ và tên    :", full_name)
    print("Phòng ban    :", department)
    print("===================================")

print("\n Đã hoàn tất onboarding cho 3 nhân sự mới!")