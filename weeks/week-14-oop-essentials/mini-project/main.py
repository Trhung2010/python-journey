"""Chạy thử mini-project Bot chiến lược với dữ liệu ngoại tuyến."""

from bot import Bot
from strategies import balanced, defensive


def main() -> None:
    """Minh họa đổi chiến lược trên cùng một đối tượng Bot."""
    state = {"position": 5, "goal": 1, "opponent_position": 6}
    bot = Bot(defensive)
    print("Chiến lược defensive:", bot.choose_action(state))

    # Đổi chiến lược trực tiếp qua thuộc tính mà không cần sửa class Bot.
    bot.strategy = balanced
    print("Chiến lược balanced:", bot.choose_action(state))
    no_opp_action = Bot(defensive).choose_action({"position": 1, "goal": 4})
    print("State không opponent:", no_opp_action)
    print("Tại đích:", Bot(balanced).choose_action({"position": 2, "goal": 2}))


if __name__ == "__main__":
    main()
