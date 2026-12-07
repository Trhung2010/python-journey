"""Bài 1: tự hoàn thành class Progress.

Gợi ý: xem lý do kiểm tra total trong examples/01_class_object.py.
"""


class Progress:
    """Quản lý completed/total và tính tỷ lệ phần trăm."""

    def __init__(self, completed: int, total: int) -> None:
        # Từ chối total <= 0 hoặc completed ngoài [0, total] để tránh chia cho 0
        # và giữ object luôn ở trạng thái hợp lệ.
        if total <= 0 or not 0 <= completed <= total:
            raise ValueError("total phải > 0 và completed phải nằm trong [0, total]")
        self.completed = completed
        self.total = total

    def percentage(self) -> float:
        """Trả về tỷ lệ hoàn thành theo phần trăm, không in hoặc sửa dữ liệu."""
        return self.completed / self.total * 100

    def __str__(self) -> str:
        """Biểu diễn Progress dạng chuỗi dễ đọc khi gọi str() hoặc print()."""
        pct = self.percentage()
        pct_text = f"{pct:.0f}" if pct.is_integer() else f"{pct:.1f}"
        return f"Progress: {self.completed}/{self.total} ({pct_text}%)"
