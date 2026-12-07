"""Lab 04 — Dict state -> guarded heuristic, COURSE-LOCAL ONLY.

NOT VUACOC PRODUCTION CONTRACT.
state yêu cầu position và goal là int trong [0..4]; opponent_position
là optional int [0..4]. Data sai -> validate False, action "wait",
mô tả "State không hợp lệ" (không nhận đó là quyết định bình thường).
"""


ACTIONS = {"left", "right", "wait"}


def validate_state(state: dict[str, object]) -> bool:
    """Kiểm keys bắt buộc, kiểu int (không bool), giới hạn 0..4."""
    if not isinstance(state, dict):
        return False
    position = state.get("position")
    goal = state.get("goal")
    if type(position) is not int or not 0 <= position <= 4:
        return False
    if type(goal) is not int or not 0 <= goal <= 4:
        return False
    if "opponent_position" in state:
        opponent = state["opponent_position"]
        if type(opponent) is not int or not 0 <= opponent <= 4:
            return False
    return True


def choose_action(state: dict[str, object]) -> str:
    """Trả action thuộc ACTIONS, không sửa state; invalid -> wait."""
    if not validate_state(state):
        return "wait"
    position = state["position"]
    goal = state["goal"]
    opponent = state.get("opponent_position")
    assert type(position) is int and type(goal) is int
    if position == goal:
        return "wait"
    if type(opponent) is int and abs(opponent - position) <= 1:
        return "wait"
    return "right" if position < goal else "left"


def explain_decision(state: dict[str, object]) -> str:
    """Trả thông báo rõ nếu invalid; otherwise giải thích position/goal/action."""
    if not validate_state(state):
        return "State không hợp lệ"
    action = choose_action(state)
    return f"position={state['position']}, goal={state['goal']}, action={action}"


if __name__ == "__main__":
    print("COURSE TEACHING MODEL — NOT VUACOC PRODUCTION CONTRACT")
