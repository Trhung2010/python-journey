"""Bài 04 — thực hành kiểm input trước khi gọi Bot Core."""

from bot_course.adapter import course_local_action


def main() -> None:
    """Gọi adapter hợp lệ và kiểm tra input bool bị từ chối."""
    result = course_local_action({"position": 3, "goal": 1})
    assert result["action"] == "left"
    print("Hành động hợp lệ:", result)

    try:
        course_local_action({"position": True, "goal": 1})
    except ValueError as error:
        print("Input bool bị từ chối:", error)


if __name__ == "__main__":
    main()
