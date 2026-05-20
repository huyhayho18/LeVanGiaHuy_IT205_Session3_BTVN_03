for i in range(3):
    employee_id = input("Nhập mã nhân viên : ")
    name = input("Nhập họ và tên nhân viên : ")
    collab_department = input("Nhập phòng ban công tác : ")
    if employee_id == "" or name == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.\n")
    else:
        print(" \n--- Phiếu Hồ sơ Điện tử --- \n")
        print(f"Mã nhân viên : {employee_id}")
        print(f"Họ và tên : {name}")
        print(f"Phòng ban công tác : {collab_department}\n")
        print("Hoàn thành khởi tạo hồ sơ . Đang kết thúc chương trình.")
