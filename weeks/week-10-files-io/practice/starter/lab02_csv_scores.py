"""Lab 02: CSV score table, explicit schema, parse numeric text."""

import csv
from pathlib import Path


def save_scores(path: Path, rows: list[dict[str, object]]) -> Path:
    """Write name,score columns; names nonempty, score real int 0..10."""
    validated: list[dict[str, object]] = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Mỗi dòng phải là dict")
        name = row.get("name")
        score = row.get("score")
        if type(name) is not str or not name.strip():
            raise ValueError("Tên không được rỗng")
        if type(score) is not int or not 0 <= score <= 10:
            raise ValueError("Điểm phải là int trong 0..10")
        validated.append({"name": name, "score": score})

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["name", "score"])
        writer.writeheader()
        writer.writerows(validated)
    return path


def load_scores(path: Path) -> list[dict[str, object]]:
    """Read CSV; validate exact header and rows; scores return as int."""
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["name", "score"]:
            raise ValueError("Header CSV phải đúng ['name', 'score']")
        loaded: list[dict[str, object]] = []
        for row in reader:
            if None in row:
                raise ValueError("Dòng CSV thừa cột")
            name = row.get("name")
            score_raw = row.get("score")
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Tên trong CSV không được rỗng")
            if not isinstance(score_raw, str):
                raise ValueError("Thiếu cột score")
            score = int(score_raw)
            if not 0 <= score <= 10:
                raise ValueError("Điểm trong CSV phải nằm trong 0..10")
            loaded.append({"name": name, "score": score})
        return loaded


if __name__ == "__main__":
    print("Hoàn thiện TODO rồi kiểm CSV round-trip.")
