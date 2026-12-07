"""Bài tập Tuần 12 — Sinh viên tự viết bốn phép kiểm thử.

Các phép kiểm tra ban đầu CỐ Ý FAIL để không tạo kết quả PASS giả.
Hãy thay mỗi pytest.fail(...) bằng câu lệnh tự viết.
"""

import pytest
from decision import choose_action, validate_turn


def test_normal_case() -> None:
    action = choose_action(position=1, goal=4)
    assert action == "right"


def test_edge_case_at_goal() -> None:
    action = choose_action(position=2, goal=2)
    assert action == "wait"


def test_invalid_turn() -> None:
    with pytest.raises(ValueError):
        validate_turn(0)


def test_regression_position_past_goal_moves_left() -> None:
    action = choose_action(position=4, goal=1)
    assert action == "left"
