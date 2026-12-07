"""Bài tương tự 02 — chuyển số lượng, tính tiền và nhận biết dữ liệu sai."""

unit_price_text = "25000"  # VND, text
quantity_text = "3"
invalid_text = "ba"

unit_price = int(unit_price_text)
quantity = int(quantity_text)
total_vnd = unit_price * quantity
print(f"Thành tiền: {total_vnd:,} VND")

if not invalid_text.isdigit():
    print(f"Tình huống sai: {invalid_text} không phải số lượng hợp lệ")
