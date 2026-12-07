"""
Bài tập 03: Trò chuyện với Python 💬
=====================================
Mục tiêu: Sử dụng input() để nhận dữ liệu từ người dùng
"""

# TODO 1: Hỏi tên người dùng và in lời chào
ten = input("Nhập tên của bạn: ").strip()
print(f"Xin chào, {ten}!")

# TODO 2: Hỏi tuổi người dùng, tính và in năm sinh
tuoi = int(input("Nhập tuổi của bạn: "))
nam_sinh = 2026 - tuoi
print(f"Năm sinh ước tính: {nam_sinh}")

# TODO 3: Hỏi người dùng nhập 2 số, tính và in tổng
so_thu_nhat = int(input("Nhập số thứ nhất: "))
so_thu_hai = int(input("Nhập số thứ hai: "))
print(f"Tổng: {so_thu_nhat} + {so_thu_hai} = {so_thu_nhat + so_thu_hai}")

# TODO 4 (Thử thách): Tạo Mad Libs mini
nhan_vat = input("Nhập tên nhân vật: ").strip()
tinh_tu = input("Nhập một tính từ: ").strip()
con_vat = input("Nhập tên con vật: ").strip()
so_luong = input("Nhập một con số: ").strip()
print(
    f"Hôm nay {nhan_vat} gặp {so_luong} chú {con_vat} rất {tinh_tu} khi học Python!"
)
