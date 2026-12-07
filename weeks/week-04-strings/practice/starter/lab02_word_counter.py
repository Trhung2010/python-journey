"""Lab 02 — Chuẩn hóa câu và đếm TỪ 'python' (không đếm chuỗi con).

Ví dụ nhập: "  PYTHON   la  Python "
Chuẩn hóa: python la python
Số từ: 3
Từ python: 2

Chuỗi rỗng -> "Câu không được rỗng".
"""

sentence = input("Câu: ")

words = sentence.lower().split()
if not words:
    print("Câu không được rỗng")
else:
    normalized = " ".join(words)
    print(f"Chuẩn hóa: {normalized}")
    print(f"Số từ: {len(words)}")
    print(f"Từ python: {words.count('python')}")
