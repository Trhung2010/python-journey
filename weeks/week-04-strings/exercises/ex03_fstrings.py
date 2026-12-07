"""
Bài tập 03: f-string formatting 💅
====================================
Mục tiêu: Định dạng output đẹp với f-string
"""

# TODO 1: Cho ten = "An", tuoi = 20, diem = 8.567
# In ra: "Học sinh An, 20 tuổi, điểm TB: 8.57"
# Gợi ý: dùng :.2f để làm tròn 2 chữ số thập phân
ten = "An"
tuoi = 20
diem = 8.567
print(f"Học sinh {ten}, {tuoi} tuổi, điểm TB: {diem:.2f}")

# TODO 2: In bảng cửu chương 5 với cột thẳng hàng
for i in range(1, 11):
    print(f"5 x {i:>2} = {5 * i:>3}")

# TODO 3: In hóa đơn mua hàng đẹp
items = [("Cà phê", 35_000), ("Bánh mì", 25_000), ("Nước suối", 10_000)]
print("===========================")
print(f"{'SẢN PHẨM':<17}{'GIÁ (VNĐ)':>10}")
print("---------------------------")
total = 0
for name, price in items:
    total += price
    print(f"{name:<17}{price:>10,}")
print("---------------------------")
print(f"{'TỔNG CỘNG':<17}{total:>10,}")
print("===========================")

# TODO 4 (Thử thách): Tạo progress bar bằng f-string
percent = int(input("Nhập phần trăm (0-100): "))
filled = max(0, min(20, percent // 5))
bar = "█" * filled + "░" * (20 - filled)
print(f"[{bar}] {percent}%")
