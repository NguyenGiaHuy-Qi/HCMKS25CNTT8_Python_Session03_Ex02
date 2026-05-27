print("hệ thống gửi email thưởng tết")
for employee_numb in range (1,4):
    print("Đang xử lí nhân viên số: ",employee_numb)
    working_days = int(input("Nhập số ngày công trong tháng: "))
    if working_days == 0:
        print("Cảnh báo nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
     bonus_amount = working_days * 200000
     print( "Đã gửi email thông báo thưởng tết cho nhân viên số: ", employee_numb, " với số tiền thưởng là: ", bonus_amount)
    
print("Đã hoàn tất quát trình duyệt thưởng cho 3 nhân viên!")
