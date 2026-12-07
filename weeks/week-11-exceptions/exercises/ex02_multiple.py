"""Exercise 02: defensive validation."""

LOCAL_ACTIONS = {"left", "right", "wait"}


def validate_action(action: str) -> str:
    if action not in LOCAL_ACTIONS:
        raise ValueError(f"Hành động không hợp lệ: {action!r}")
    return action


print(validate_action("wait"))
