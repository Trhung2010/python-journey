"""
Bài tập 01: Biến trong Python 📦
=================================
Mục tiêu: Hiểu cách khai báo và sử dụng biến
"""

# TODO 1: Tạo 4 biến lưu thông tin cá nhân
ten = "An"
tuoi = 20
diem_tb = 8.5
dang_hoc = True
print(ten, type(ten))
print(tuoi, type(tuoi))
print(diem_tb, type(diem_tb))
print(dang_hoc, type(dang_hoc))

# TODO 2: Hoán đổi giá trị 2 biến KHÔNG dùng biến tạm
a = 10
b = 20
a, b = b, a
print(f"Sau hoán đổi: a = {a}, b = {b}")

# TODO 3: Augmented assignment
x = 100
x += 10
print(x)
x -= 20
print(x)
x *= 2
print(x)
x //= 3
print(x)

# TODO 4 (Thử thách): Multiple assignment
ho, ten, tuoi = "Nguyễn", "An", 20
print(f"Họ tên: {ho} {ten}, {tuoi} tuổi")
