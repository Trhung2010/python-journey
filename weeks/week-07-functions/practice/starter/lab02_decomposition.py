"""Lab 02 — Decomposition: validate -> subtotal -> discount.

Giữ số tiền bằng int VND; giảm giá làm tròn XUỐNG số nguyên đồng.
calculate_final(25_000, 2, 10) == 45_000.
calculate_final(25_000, 2) == 50_000.
"""


def is_valid_order(price: int, quantity: int, percent: int) -> bool:
    """True khi cả ba input là int (không phải bool) trong phạm vi."""
    if type(price) is not int or type(quantity) is not int or type(percent) is not int:
        return False
    return price >= 0 and quantity > 0 and 0 <= percent <= 100


def calculate_subtotal(price: int, quantity: int) -> int:
    """Tính tạm tính sau khi kiểm price và quantity."""
    if not is_valid_order(price, quantity, 0):
        raise ValueError("price hoặc quantity không hợp lệ")
    return price * quantity


def calculate_final(price: int, quantity: int, percent: int = 0) -> int:
    """Ghép các bước, trả tổng sau giảm, làm tròn xuống số nguyên VND."""
    if not is_valid_order(price, quantity, percent):
        raise ValueError("Tham số đơn hàng không hợp lệ")
    amount = calculate_subtotal(price, quantity)
    return amount * (100 - percent) // 100


if __name__ == "__main__":
    print("Tự hoàn thiện ba hàm rồi thử tính hóa đơn.")
