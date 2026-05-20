total_revenue = 0
count = 0

for i in range(1, 8):
    revenue = float(input(f"nhập doanh thu ngày {i}: "))
    total_revenue = total_revenue + revenue

    if(revenue >= 5000000):
        count += 1

everage_money = total_revenue / 7

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"tổng doanh thu cả tuần: {total_revenue}")
print(f"doanh thu trung bình mỗi ngày: {everage_money}")
print(f"số ngày đạt doanh thu mục tiêu ( >= 5.000.000 vnd): {count} ngày")

