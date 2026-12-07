"""Lab 04: except vs else vs finally; log every attempt.

valid_score(raw, audit) returns int 0..10 or None. For invalid
text append "invalid", for successful conversion append "converted".
Always append "attempt:<raw>" in finally, even if TypeError propagates.
"""


def valid_score(raw: str, audit: list[str]) -> int | None:
    """Parse score and record events in a caller-owned list."""
    try:
        score = int(raw)
    except ValueError:
        audit.append("invalid")
        return None
    else:
        audit.append("converted")
        return score if 0 <= score <= 10 else None
    finally:
        audit.append(f"attempt:{raw!r}")


if __name__ == "__main__":
    print("Hoàn thiện TODO; dùng self-check để xác nhận event order.")
