"""Exercise 01: expected bad input."""

raw_turn = "not-a-number"
try:
    turn = int(raw_turn)
except ValueError:
    print(f"Lượt chơi không hợp lệ: {raw_turn!r} không phải số nguyên")
else:
    print(turn)
