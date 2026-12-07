"""Bài 3: Animal và Dog minh họa quan hệ kế thừa đơn giản."""


class Animal:
    """Lớp cơ sở đại diện cho một động vật có tên."""

    def __init__(self, name: str) -> None:
        self.name = name


class Dog(Animal):
    """Dog kế thừa thuộc tính name từ Animal và thêm hành vi sủa."""

    def speak(self) -> str:
        """Trả về tiếng sủa kèm tên của Dog."""
        return f"{self.name}: woof"


# Câu hỏi tự luận:
# 1. Vì sao Dog 'là một' Animal?
#    Dog là một loài động vật cụ thể mang đầy đủ đặc điểm chung của Animal (như có tên)
#    và mở rộng thêm hành vi riêng (speak), nên quan hệ "is-a" là tự nhiên và hợp lý.
# 2. Khi nào việc kế thừa là không cần thiết?
#    Khi đối tượng chỉ "có một" (has-a) thành phần hoặc hành vi cần thay đổi linh hoạt
#    lúc chạy (như Bot và strategy); khi đó nên dùng composition thay cho inheritance.
