"""Starter for the Student Manager alternative midterm track."""


def calculate_average(student: dict[str, object]) -> float:
    """Return the average of the student's scores."""
    scores = student.get("scores", [])
    if not isinstance(scores, list) or not scores:
        return 0.0
    return sum(float(score) for score in scores) / len(scores)


def classify_student(average: float) -> str:
    """Return an explainable classification from an average."""
    if average >= 8.0:
        return "Giỏi"
    if average >= 6.5:
        return "Khá"
    if average >= 5.0:
        return "Trung bình"
    return "Cần cố gắng"


def find_student(
    students: list[dict[str, object]], query: str
) -> dict[str, object] | None:
    """Return the first case-insensitive name match."""
    target = query.strip().lower()
    if not target:
        return None
    for student in students:
        name = student.get("name")
        if isinstance(name, str) and name.strip().lower() == target:
            return student
    return None


def main() -> None:
    """Run the starter with nested sample data."""
    students = [
        {"name": "An", "scores": [8.0, 9.0, 7.0]},
        {"name": "Bình", "scores": [7.0, 6.0, 8.0]},
    ]
    for student in students:
        average = calculate_average(student)
        print(f"{student['name']}: {average:.1f} — {classify_student(average)}")


if __name__ == "__main__":
    main()
