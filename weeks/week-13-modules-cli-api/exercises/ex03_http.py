"""Bài 03 — đọc HTTP response GIẢ, không gọi urlopen/network."""

from bot_course.http_foundation import parse_json_response

FIXTURE = b'{"lesson": 13}'


def main() -> None:
    """Đọc HTTP response giả và bắt ValueError khi gặp status 500."""
    data = parse_json_response(200, FIXTURE)
    print(data)  # Giữ bằng chứng {'lesson': 13} của bài kiểm tra có sẵn.
    assert data["lesson"] == 13
    print("Lesson:", data["lesson"])

    try:
        parse_json_response(500, FIXTURE)
    except ValueError as error:
        print("Bắt lỗi HTTP đúng cách:", error)


if __name__ == "__main__":
    main()
