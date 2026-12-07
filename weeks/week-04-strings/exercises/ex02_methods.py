"""
Bài tập 02: Phương thức chuỗi 🛠️
===================================
Mục tiêu: Dùng thành thạo các string methods
"""

# TODO 1: Cho email = "  User@Example.COM  "
# Chuẩn hóa email: xóa khoảng trắng, chuyển thường
# In kết quả: "user@example.com"
email = "  User@Example.COM  "
print(email.strip().lower())

# TODO 2: Cho sentence = "hello world python programming"
sentence = "hello world python programming"
print(sentence.title())
print(sentence.count("o"))
print(sentence.replace("python", "PYTHON"))

# TODO 3: Nhập họ tên đầy đủ, tách ra họ và tên
ho_ten = input("Nhập họ tên đầy đủ: ").strip().split()
if ho_ten:
    print(f'Họ: "{ho_ten[0]}", Tên: "{ho_ten[-1]}"')

# TODO 4: Kiểm tra tên file hợp lệ
ten_file = input("Nhập tên file: ").strip()
print(ten_file.endswith((".py", ".txt", ".csv")))

# TODO 5 (Thử thách): Mã hóa Caesar
van_ban = input("Nhập chuỗi cần mã hóa: ")
shift = int(input("Nhập bước dịch: "))
ket_qua = []
for ch in van_ban:
    if "a" <= ch <= "z":
        ket_qua.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
    elif "A" <= ch <= "Z":
        ket_qua.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
    else:
        ket_qua.append(ch)
print("".join(ket_qua))
