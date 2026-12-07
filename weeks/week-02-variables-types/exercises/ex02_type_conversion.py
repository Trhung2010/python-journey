"""
Bài tập 02: Chuyển đổi kiểu dữ liệu 🔄
=========================================
Mục tiêu: Thành thạo int(), float(), str(), bool()
"""

# TODO 1: Cho so_text = "42"
so_text = "42"
ket_qua = int(so_text) + 8
print(ket_qua)

# TODO 2: Cho pi = 3.14159
pi = 3.14159
print(int(pi))

# TODO 3: Kiểm tra bool() của các giá trị sau và in kết quả
print(bool(0))
print(bool(1))
print(bool(""))
print(bool("hello"))
print(bool([]))
print(bool([1, 2]))

# TODO 4: Nhập chiều cao (m) và cân nặng (kg) từ người dùng
chieu_cao = float(input("Chiều cao (m): "))
can_nang = float(input("Cân nặng (kg): "))
bmi = can_nang / (chieu_cao**2)
print(f"BMI: {bmi:.1f}")

# TODO 5 (Thử thách): Nhập số giây, chuyển sang giờ:phút:giây
tong_giay = int(input("Số giây: "))
gio = tong_giay // 3600
phut = (tong_giay % 3600) // 60
giay = tong_giay % 60
print(f"{gio} giờ {phut} phút {giay} giây")
