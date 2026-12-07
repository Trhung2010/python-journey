"""Lab 03 — Set operations và unique-in-order.

compare_skills({"dict","set"}, {"set","loop"}) trả 4 nhóm dạng set.
unique_in_order(["a","b","a"]) -> ["a","b"].
Không sửa list/set nguồn; empty input cũng phải chạy.
"""


def compare_skills(first: set[str], second: set[str]) -> dict[str, set[str]]:
    """Trả common, only_first, only_second, all dưới dạng set."""
    return {
        "common": first & second,
        "only_first": first - second,
        "only_second": second - first,
        "all": first | second,
    }


def unique_in_order(items: list[str]) -> list[str]:
    """Loại trùng nhưng giữ thứ tự xuất hiện đầu tiên."""
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


if __name__ == "__main__":
    print("Hoàn thành hai TODO, chạy thử trường hợp list rỗng.")
