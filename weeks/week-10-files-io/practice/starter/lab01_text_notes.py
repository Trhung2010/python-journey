"""Lab 01: write and read UTF-8 lines at an explicit Path.

Starter functions must work inside any temporary directory.
See practice/README.md. Do not hardcode cwd or sample output paths.
"""

from pathlib import Path


def save_notes(path: Path, lines: list[str]) -> Path:
    """Create parent folders, save each note on its own line; return path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(lines) + "\n" if lines else ""
    with path.open("w", encoding="utf-8") as handle:
        handle.write(content)
    return path


def load_notes(path: Path) -> list[str]:
    """Read UTF-8 notes. Missing file must raise FileNotFoundError."""
    with path.open("r", encoding="utf-8") as handle:
        return handle.read().splitlines()


if __name__ == "__main__":
    print("Hoàn thiện hai hàm trước khi chạy self-check.")
