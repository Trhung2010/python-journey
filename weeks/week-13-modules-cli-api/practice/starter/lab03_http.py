"""Lab 3 — đọc HTTP response giả lập, KHÔNG gọi mạng.

Dùng bot_course.http_foundation.parse_json_response và
practice.study_core.status_for_score.
"""


from bot_course.http_foundation import parse_json_response

from practice.study_core import status_for_score


def read_score_response(status: int, body: bytes) -> dict[str, object]:
    """Đọc HTTP status + JSON body, kiểm tra trường score và phân loại."""
    data = parse_json_response(status, body)
    if "score" not in data:
        raise ValueError("Response thiếu trường score")
    score = data["score"]
    status_label = status_for_score(score)  # type: ignore[arg-type]
    return {"score": score, "status": status_label}


def main() -> None:
    print(read_score_response(200, b'{"score": 8}'))


if __name__ == "__main__":
    main()
