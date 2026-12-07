"""
Bài tập 03: Máy tính nhận input 🖥️
====================================
Mục tiêu: Kết hợp input() với tính toán
"""

# TODO 1: Nhập 2 số từ người dùng, in ra tổng, hiệu, tích, thương
so_a = float(input("Số thứ nhất: "))
so_b = float(input("Số thứ hai: "))
print("Tổng:", so_a + so_b)
print("Hiệu:", so_a - so_b)
print("Tích:", so_a * so_b)
print("Thương:", so_a / so_b)

# TODO 2: Nhập bán kính hình tròn, tính và in:
pi = 3.14159
ban_kinh = float(input("Bán kính: "))
dien_tich = pi * (ban_kinh**2)
chu_vi = 2 * pi * ban_kinh
print(f"Diện tích: {dien_tich:.2f}")
print(f"Chu vi: {chu_vi:.2f}")

# TODO 3: Nhập giá gốc và % giảm giá
gia_goc = float(input("Giá gốc: "))
giam_phan_tram = float(input("Giảm (%): "))
gia_sau_giam = gia_goc * (1 - giam_phan_tram / 100)
print("Giá sau giảm:", gia_sau_giam)

# TODO 4 (Thử thách): Máy đổi tiền
tien_vnd = float(input("Số tiền VNĐ: "))
ty_gia = float(input("Tỷ giá USD/VNĐ: "))
print(f"USD: {tien_vnd / ty_gia:.2f}")
