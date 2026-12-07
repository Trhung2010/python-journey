"""Lab 01: catch the expected ValueError, not every exception."""


def safe_int(raw: str) -> int | None:
    """Return parsed integer; invalid numeric text -> None.

    Wrong program input type (e.g. None) should still raise TypeError.
    """
    try:
        return int(raw)
    except ValueError:
        return None


if __name__ == "__main__":
    print("Giải TODO và kiểm safe_int('42'), safe_int('bad').")
