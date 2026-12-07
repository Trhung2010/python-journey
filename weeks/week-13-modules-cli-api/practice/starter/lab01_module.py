"""Lab 1 — IMPORT + MAIN GUARD.

Bài tập:
1. Import status_for_score từ practice.study_core.
2. describe_score(7.5) -> "Điểm 7.5: Đạt".
3. describe_score(3) -> "Điểm 3: Cần luyện tập".
4. Khi import file, không tự in. Xem GUIDED-LABS.md trước.
"""


from practice.study_core import status_for_score


def describe_score(score: int | float) -> str:
    """Trả về chuỗi mô tả điểm dựa trên status_for_score."""
    return f"Điểm {score}: {status_for_score(score)}"


def main() -> None:
    print(describe_score(7.5))


if __name__ == "__main__":
    main()
