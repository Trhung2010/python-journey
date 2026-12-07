"""Lab 03: JSON course-local replay, parse is not schema validation.

COURSE LOCAL FORMAT — NOT VUACOC PRODUCTION FORMAT.
"""

import json
from pathlib import Path

FORMAT = "COURSE LOCAL FORMAT"
COMPAT = "NOT VUACOC PRODUCTION FORMAT"
ACTIONS = {"left", "right", "wait"}


def validate_replay(data: object) -> bool:
    """Required labels + turns list; each turn int >=1 and legal action."""
    if not isinstance(data, dict):
        return False
    if data.get("format") != FORMAT:
        return False
    if data.get("production_compatibility") != COMPAT:
        return False
    turns = data.get("turns")
    if not isinstance(turns, list):
        return False
    for entry in turns:
        if not isinstance(entry, dict):
            return False
        turn = entry.get("turn")
        action = entry.get("action")
        if type(turn) is not int or turn < 1:
            return False
        if type(action) is not str or action not in ACTIONS:
            return False
    return True


def save_replay(path: Path, replay: dict[str, object]) -> Path:
    """Validate before writing, UTF-8 JSON with ensure_ascii=False."""
    if not validate_replay(replay):
        raise ValueError("Dữ liệu replay không đúng schema")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(replay, handle, ensure_ascii=False, indent=2)
    return path


def load_replay(path: Path) -> dict[str, object]:
    """Read/parse/validate; JSONDecodeError or FileNotFoundError propagate."""
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not validate_replay(data):
        raise ValueError("File JSON không đúng schema replay")
    return data


if __name__ == "__main__":
    print("COURSE LOCAL FORMAT — NOT VUACOC PRODUCTION FORMAT")
