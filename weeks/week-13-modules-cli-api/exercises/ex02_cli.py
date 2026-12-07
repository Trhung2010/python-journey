"""Bài 02 — thêm argparse --turn và kiểm lỗi người dùng."""

import argparse


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description="Bộ đếm lượt học")
    result.add_argument("--turn", type=int, required=True, help="Số lượt (>= 1)")
    return result


def main() -> None:
    """Parse --turn và kiểm tra số lượt dương."""
    arg_parser = parser()
    args = arg_parser.parse_args()
    if args.turn < 1:
        arg_parser.error("--turn phải lớn hơn hoặc bằng 1")
    print(f"Lượt học: {args.turn}")


if __name__ == "__main__":
    main()
