"""Module định nghĩa class Bot dùng composition để ủy nhiệm chiến lược."""

from collections.abc import Callable

Strategy = Callable[[dict[str, int]], str]


class Bot:
    """Bot nhận một hàm chiến lược và có thể thay đổi lúc chạy."""

    def __init__(self, strategy: Strategy) -> None:
        self.strategy = strategy

    def choose_action(self, state: dict[str, int]) -> str:
        """Ủy nhiệm quyết định hành động cho chiến lược hiện tại."""
        return self.strategy(state)
