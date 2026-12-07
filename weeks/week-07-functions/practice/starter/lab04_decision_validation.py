"""Lab 04 — Decision function: input -> validate -> action.

MÔ HÌNH GIẢNG DẠY, KHÔNG PHẢI VUACOC PRODUCTION CONTRACT.
minutes: int 0..60, confused: bool thật (không nhận chuỗi "False").
Action: stop nếu minutes=0; review nếu confused; còn lại practice.
"""


def choose_study_action(minutes: int, confused: bool) -> str:
    """Trả stop/review/practice ổn định; invalid input -> ValueError."""
    if type(minutes) is not int or not 0 <= minutes <= 60:
        raise ValueError("minutes phải là int trong khoảng 0..60")
    if type(confused) is not bool:
        raise ValueError("confused phải là bool")
    if minutes == 0:
        return "stop"
    if confused:
        return "review"
    return "practice"


if __name__ == "__main__":
    print("Thử input (0, True), (15, True), (15, False), (61, False).")
