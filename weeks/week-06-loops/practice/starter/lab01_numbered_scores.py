"""Lab 01 — for + enumerate + zip strict; không cần functions.

Yêu cầu in 3 dòng theo thứ tự và một dòng tổng điểm.
Xem practice/README.md, tự hoàn thành TODO.
"""

names = ["An", "Bình", "Chi"]
scores = [8, 9, 7]

total = 0
for position, (name, score) in enumerate(zip(names, scores, strict=True), start=1):
    print(f"{position}. {name}: {score}")
    total += score
print(f"Tổng điểm: {total}")
