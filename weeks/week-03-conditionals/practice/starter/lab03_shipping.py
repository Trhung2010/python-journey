"""Lab 03 — Guard và thứ tự ưu tiên: phí giao hàng giả lập.

Input: tổng đơn hàng (VND), thành viên y/n, giao nhanh y/n.
Miễn phí nếu amount >= 200000 HOẶC (member và amount >= 100000).
Nếu không miễn phí: giao nhanh 50000, giao thường 30000.
Dữ liệu sai -> "Dữ liệu không hợp lệ".
"""

amount_text = input("Tổng tiền VND: ").strip()
member_text = input("Thành viên (y/n): ").strip().lower()
express_text = input("Giao nhanh (y/n): ").strip().lower()

if (
    not (amount_text.isascii() and amount_text.isdigit())
    or member_text not in ("y", "n")
    or express_text not in ("y", "n")
):
    print("Dữ liệu không hợp lệ")
else:
    amount = int(amount_text)
    is_member = member_text == "y"
    is_express = express_text == "y"
    if amount >= 200_000 or (is_member and amount >= 100_000):
        fee = 0
    elif is_express:
        fee = 50_000
    else:
        fee = 30_000
    print(f"Phí giao hàng: {fee:,} VND")
