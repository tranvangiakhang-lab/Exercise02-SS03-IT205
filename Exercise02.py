print("=== HỆ THỐNG TÍNH THƯỞNG TẾT ===")

for employee_number in range(1, 4):

    print("\nĐang xử lý nhân viên số:", employee_number)

    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days <= 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng, không xét duyệt thưởng.")
        continue

    bonus_amount = working_days * 200000

    print("=> Đã gửi EMAIL: Chúc mừng bạn được", bonus_amount, "VND tiền thưởng!")

print("\n=== Hoàn tất quá trình duyệt thưởng cho 3 nhân viên! ===")