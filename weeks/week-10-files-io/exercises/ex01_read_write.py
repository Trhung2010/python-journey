"""Exercise 01: pathlib and UTF-8 text."""

from pathlib import Path

WEEK_ROOT = Path(__file__).resolve().parents[1]
path = WEEK_ROOT / ".learner-output" / "week10.txt"
path.parent.mkdir(parents=True, exist_ok=True)
with path.open("w", encoding="utf-8") as handle:
    handle.write("Dòng 1: Học pathlib\nDòng 2: Ghi file UTF-8\n")

with path.open("r", encoding="utf-8") as handle:
    for index, line in enumerate(handle.read().splitlines(), start=1):
        print(f"{index}: {line}")
