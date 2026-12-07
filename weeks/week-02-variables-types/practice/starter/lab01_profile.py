"""Bài tương tự 01 — biến, type và chuyển tuổi từ text sang int.

Hãy đọc PRACTICE-GUIDE.md và đoán kết quả trước khi sửa TODO.
"""

name = "An"
age_text = "18"  # str, chưa phải int
is_learning = True

age = int(age_text)
print(f"Tên: {name}")
print(f"Tuổi năm sau: {age + 1}")
print(f"Kiểu tuổi: {type(age).__name__}")
print(f"Đang học: {is_learning}")
