"""Lab 01 — Index, slice và chuỗi rỗng.

Nhập từ khóa bất kỳ; ví dụ Python:
Đầu: P
Cuối: n
Đảo: nohtyP
Độ dài: 6

Nếu chỉ nhập khoảng trắng: Từ khóa không được rỗng.
Đọc practice/README.md và tự viết TODO, không mở solutions ngay.
"""

keyword = input("Từ khóa: ").strip()

if not keyword:
    print("Từ khóa không được rỗng")
else:
    print(f"Đầu: {keyword[0]}")
    print(f"Cuối: {keyword[-1]}")
    print(f"Đảo: {keyword[::-1]}")
    print(f"Độ dài: {len(keyword)}")
