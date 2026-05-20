print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")

    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue

    bonus_amount = working_days * 200000
    print("→ Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("--------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

'''
Lỗi xảy ra vì sau khi kiểm tra working_days == 0,
chương trình chỉ in cảnh báo nhưng không dừng lần lặp hiện tại,
nên vẫn tiếp tục chạy xuống phần tính thưởng.

Thêm continue giúp bỏ qua các câu lệnh phía dưới
và chuyển sang nhân viên tiếp theo.
'''