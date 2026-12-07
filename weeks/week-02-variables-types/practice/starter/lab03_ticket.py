"""Bài tương tự 03 — nhập tên, số vé và in hóa đơn f-string.

Dữ liệu nhập hợp lệ: Lan + 2 -> Lan: 2 vé, tổng 24,000 VND.
Không hợp lệ: abc / 0 / -1 -> Số vé không hợp lệ (không in hóa đơn).
"""

unit_price_vnd = 12_000

name = input("Tên: ").strip()
quantity_text = input("Số vé: ").strip()

if quantity_text.isdigit():
    quantity = int(quantity_text)
    if quantity > 0:
        total = quantity * unit_price_vnd
        print(f"{name}: {quantity} vé, tổng {total:,} VND")
    else:
        print("Số vé không hợp lệ")
else:
    print("Số vé không hợp lệ")
