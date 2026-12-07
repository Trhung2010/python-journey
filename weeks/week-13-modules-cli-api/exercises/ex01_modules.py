"""Bài 01 — tự hoàn thành import, main guard. Chạy với python -m."""

from bot_course.core import choose_action


def main() -> None:
    """Gọi choose_action(1, 4) và in hành động."""
    print(f"Hành động: {choose_action(1, 4)}")


if __name__ == "__main__":
    main()
