      
total_amount = 0
flag = 0

for i in range(1, 8, 1):
    amount_input = int(input(f"Nhập doanh thu ngày thứ {i}: "))
    total_amount = total_amount + amount_input
    if amount_input > 5000000 :
        flag = flag + 1

print("--- BÁO CÁO DOANH THU MỘT TUẦN CỦA RIKKEI STORE ---")
print("Tổng doanh thu của cả tuần: ", total_amount, "VND")

avg_amount = total_amount / 7
print("Doanh thu trung bình mỗi ngày: ", avg_amount, "VND")
print("Số ngày đạt được mức doanh thu trên 5.000.000 VND: ", flag, "ngày")

    