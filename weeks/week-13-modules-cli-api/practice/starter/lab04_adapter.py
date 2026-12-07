"""Lab 4 — adapter chuyển form dict thành báo cáo.

Nhớ kiểm dict, student là chuỗi không rỗng và score thuộc 0..10.
"""


from practice.study_core import status_for_score


def make_student_report(payload: dict[str, object]) -> dict[str, object]:
    """Validate payload từ form và gọi status_for_score từ core."""
    if not isinstance(payload, dict):
        raise ValueError("Payload phải là dict")
    student = payload.get("student")
    if type(student) is not str or not student.strip():
        raise ValueError("Tên sinh viên phải là chuỗi không rỗng")
    if "score" not in payload:
        raise ValueError("Thiếu trường score")
    score = payload["score"]
    status = status_for_score(score)  # type: ignore[arg-type]
    return {"student": student.strip(), "score": score, "status": status}


def main() -> None:
    print(make_student_report({"student": "  An  ", "score": 7.5}))


if __name__ == "__main__":
    main()
