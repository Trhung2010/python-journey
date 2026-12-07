"""Lab 02 — while có điều kiện dừng; nhận input là số nguyên 0..5.

3 -> "Còn: 3", "Còn: 2", "Còn: 1", "Kết thúc"
0 -> "Kết thúc" (không có dòng "Còn").
abc, -1, 6, rỗng -> "Dữ liệu không hợp lệ".
"""

raw = input("Bắt đầu (0..5): ").strip()

if not (raw.isascii() and raw.isdigit()):
    print("Dữ liệu không hợp lệ")
else:
    remaining = int(raw)
    if 0 <= remaining <= 5:
        while remaining > 0:
            print(f"Còn: {remaining}")
            remaining -= 1
        print("Kết thúc")
    else:
        print("Dữ liệu không hợp lệ")
