"""Lab 03 — Scope: caller sở hữu list ghi chú, hàm nhận qua parameter.

Một hàm cố ý cập nhật list caller là add_note; hai hàm còn lại chỉ đọc.
Không dùng biến global để giữ danh sách.
"""


def add_note(notes: list[str], text: str) -> bool:
    """Strip và thêm nếu nội dung không rỗng; trả True nếu đã thêm."""
    stripped = text.strip()
    if not stripped:
        return False
    notes.append(stripped)
    return True


def count_notes(notes: list[str]) -> int:
    """Đếm số ghi chú được caller truyền vào."""
    return len(notes)


def search_notes(notes: list[str], keyword: str) -> list[str]:
    """Tìm ghi chú chứa keyword (không phân biệt hoa/thường).

    Nếu keyword chỉ có khoảng trắng, trả [] và không sửa notes.
    """
    normalized = keyword.strip().lower()
    if not normalized:
        return []
    result: list[str] = []
    for note in notes:
        if normalized in note.lower():
            result.append(note)
    return result


if __name__ == "__main__":
    print("Thử tạo list local rồi gọi lần lượt ba hàm.")
