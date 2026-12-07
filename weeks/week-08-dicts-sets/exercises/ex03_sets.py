"""Exercise 03: uniqueness, membership và set operations."""


def phan_tich_mon_hoc(
    semester_one: set[str], semester_two: set[str]
) -> dict[str, set[str]]:
    """Trả các nhóm common, only_one, only_two và all."""
    return {
        "common": semester_one & semester_two,
        "only_one": semester_one - semester_two,
        "only_two": semester_two - semester_one,
        "all": semester_one | semester_two,
    }


def loai_trung_giu_thu_tu(words: list[str]) -> list[str]:
    """Loại từ trùng nhưng giữ thứ tự xuất hiện đầu tiên."""
    seen: set[str] = set()
    result: list[str] = []
    for word in words:
        if word not in seen:
            seen.add(word)
            result.append(word)
    return result


def tu_chung(first: str, second: str) -> set[str]:
    """Trả các từ lowercase xuất hiện trong cả hai câu."""
    return set(first.lower().split()) & set(second.lower().split())


def la_anagram(first: str, second: str) -> bool:
    """Kiểm tra hai chuỗi có cùng ký tự và số lần xuất hiện."""
    clean_first = "".join(ch for ch in first.lower() if not ch.isspace())
    clean_second = "".join(ch for ch in second.lower() if not ch.isspace())
    if len(clean_first) != len(clean_second):
        return False
    counts: dict[str, int] = {}
    for ch in clean_first:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in clean_second:
        counts[ch] = counts.get(ch, 0) - 1
    return all(value == 0 for value in counts.values())


if __name__ == "__main__":
    print(loai_trung_giu_thu_tu(["dict", "set", "dict"]))
