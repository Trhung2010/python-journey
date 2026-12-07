"""Lab 01 — Hàm RETURN giá trị, không chỉ print.

calculate_total(12_000, 2) == 24_000
calculate_total(12_000, 2, 5_000) == 29_000
price âm, quantity <=0, shipping âm, bool thay số -> ValueError.
Học theo PRACTICE/README.md trước khi mở solutions.
"""


def calculate_total(price: int, quantity: int, shipping: int = 0) -> int:
    """Trả về thành tiền (VND) khi dữ liệu hợp lệ; ngược lại raise ValueError."""
    if type(price) is not int or type(quantity) is not int or type(shipping) is not int:
        raise ValueError("price, quantity và shipping phải là int")
    if price < 0 or quantity <= 0 or shipping < 0:
        raise ValueError("price >= 0, quantity > 0 và shipping >= 0")
    return price * quantity + shipping


if __name__ == "__main__":
    print("Tự làm TODO rồi thử calculate_total(12_000, 2).")
