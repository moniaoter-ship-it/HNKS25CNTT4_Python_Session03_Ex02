print(" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT --- ")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân vien số", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input ("Nhập số ngày công trong tháng: "))

# Kiểm tra diều kiện
# khi chạy dữ liệu ko có lẹnh dừng hay chuyển tiếp nó se tiếp tục chạy lệnh chúc mừng nên em thêm else vào để nếu nó vào 0 thì nó sẽ in cái kia ra luôn ko in chúc mừng
    if working_days == 0:
        print ("CANH BAO: Nhan vien nghi ca thang. Khong xet duyet thuong.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiên thưởng!")
        print("---------------------------------------- In")

        print ("Đã hoàn tat qua trình duyệt thường cho 3 nhân viên!")