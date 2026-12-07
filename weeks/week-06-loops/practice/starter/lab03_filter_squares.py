"""Lab 03 — break/continue + list comprehension.

Lọc từ 1..10, bỏ bội số 3, dừng khi vượt 8.
Sau đó bình phương các số CHẴN đã chọn bằng comprehension.
"""

selected: list[int] = []

for number in range(1, 11):
    if number % 3 == 0:
        continue
    if number > 8:
        break
    selected.append(number)

squares = [n**2 for n in selected if n % 2 == 0]
print(f"Đã chọn: {selected}")
print(f"Bình phương chẵn: {squares}")
