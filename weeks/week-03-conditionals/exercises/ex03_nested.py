"""
Bài tập 03: Điều kiện lồng nhau 🪆
====================================
Mục tiêu: Xử lý logic phức tạp với if lồng nhau
"""

# TODO 1: ATM rút tiền
so_du = int(input("Số dư hiện tại: "))
so_tien_rut = int(input("Số tiền muốn rút: "))
if so_tien_rut <= 0:
    print("Số tiền rút phải dương")
elif so_tien_rut > so_du:
    print("Số dư không đủ")
elif so_tien_rut % 50_000 != 0:
    print("Số tiền rút phải là bội số của 50,000")
else:
    print(f"Rút thành công {so_tien_rut:,} VND, còn {so_du - so_tien_rut:,} VND")

# TODO 2: Xếp loại BMI
height = float(input("Chiều cao (m): "))
weight = float(input("Cân nặng (kg): "))
bmi = weight / (height**2)
if bmi < 18.5:
    print(f"BMI {bmi:.1f}: Thiếu cân, nên bổ sung dinh dưỡng")
elif bmi < 25:
    print(f"BMI {bmi:.1f}: Bình thường, rất tốt!")
elif bmi < 30:
    print(f"BMI {bmi:.1f}: Thừa cân, nên điều chỉnh chế độ ăn")
else:
    print(f"BMI {bmi:.1f}: Béo phì, khuyến nghị gặp bác sĩ")

# TODO 3: Máy bán vé xem phim
loai_ve = input("Loại vé (thuong/vip): ").strip().lower()
ngay = input("Ngày (thuong/cuoi_tuan): ").strip().lower()
tuoi = int(input("Tuổi: "))
gia = 120_000 if loai_ve == "vip" else 80_000
if ngay == "cuoi_tuan":
    gia = int(gia * 1.3)
if tuoi < 12 or tuoi >= 65:
    gia = int(gia * 0.5)
elif 18 <= tuoi <= 25:
    gia = int(gia * 0.8)
print(f"Giá vé cuối cùng: {gia:,} VND")
