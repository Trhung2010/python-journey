"""Exercise 03: JSON-compatible replay data."""

import json
from pathlib import Path

WEEK_ROOT = Path(__file__).resolve().parents[1]
path = WEEK_ROOT / ".learner-output" / "replay.json"
replay = {
    "format": "COURSE LOCAL FORMAT",
    "production_compatibility": "NOT VUACOC PRODUCTION FORMAT",
    "turns": [],
}
path.parent.mkdir(parents=True, exist_ok=True)
with path.open("w", encoding="utf-8") as handle:
    json.dump(replay, handle, ensure_ascii=False, indent=2)

with path.open("r", encoding="utf-8") as handle:
    loaded = json.load(handle)

if (
    loaded.get("format") == "COURSE LOCAL FORMAT"
    and loaded.get("production_compatibility") == "NOT VUACOC PRODUCTION FORMAT"
):
    print(loaded["turns"])
else:
    raise ValueError("Replay thiếu nhãn định dạng hợp lệ")
