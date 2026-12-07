"""Lab 02 — Nested dict/list: dữ liệu bắt buộc và tùy chọn.

{"name":"An","scores":[8,9,7],"progress":{"week":8}}
-> "An: trung bình 8.0, tuần 8"
Thiếu progress -> "An: trung bình 8.0, tuần chưa rõ"
Thiếu name/scores, scores rỗng/sai kiểu -> "Dữ liệu không hợp lệ".
"""


def summarize_learner(learner: dict[str, object]) -> str:
    """Tạo báo cáo; không được sửa bất kỳ dữ liệu đầu vào nào."""
    if not isinstance(learner, dict):
        return "Dữ liệu không hợp lệ"

    name = learner.get("name")
    scores = learner.get("scores")
    if type(name) is not str or not name.strip():
        return "Dữ liệu không hợp lệ"
    if not isinstance(scores, list) or not scores:
        return "Dữ liệu không hợp lệ"
    if not all(type(score) is int and 0 <= score <= 10 for score in scores):
        return "Dữ liệu không hợp lệ"

    week_label = "tuần chưa rõ"
    if "progress" in learner:
        progress = learner["progress"]
        if not isinstance(progress, dict):
            return "Dữ liệu không hợp lệ"
        if "week" in progress:
            week = progress["week"]
            if type(week) is not int or not 1 <= week <= 15:
                return "Dữ liệu không hợp lệ"
            week_label = f"tuần {week}"

    avg = sum(scores) / len(scores)
    return f"{name.strip()}: trung bình {avg:.1f}, {week_label}"


if __name__ == "__main__":
    print("Hoàn thiện TODO và thử normal/missing optional/invalid.")
