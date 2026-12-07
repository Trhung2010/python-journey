"""Các hàm chiến lược độc lập cho Bot, không làm biến đổi state đầu vào."""


def move_toward_goal(state: dict[str, int]) -> str:
    """Đi một bước về phía đích trên trục một chiều."""
    if state["position"] < state["goal"]:
        return "right"
    if state["position"] > state["goal"]:
        return "left"
    return "wait"


def defensive(state: dict[str, int]) -> str:
    """Đứng yên khi đối thủ ở cách tối đa 1 ô; thiếu dữ liệu vẫn chạy bình thường."""
    opponent = state.get("opponent_position")
    if opponent is not None and abs(opponent - state["position"]) <= 1:
        return "wait"
    return move_toward_goal(state)


def balanced(state: dict[str, int]) -> str:
    """Luôn ưu tiên tiến về phía đích ở cả hai chiều."""
    return move_toward_goal(state)
