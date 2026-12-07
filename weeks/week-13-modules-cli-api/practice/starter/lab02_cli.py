"""Lab 2 — CLI: argparse --score, JSON, exit code 0/2.

Gợi ý: from practice.study_core import status_for_score
         import argparse, json, sys
"""


import argparse
import json
import sys

from practice.study_core import status_for_score


def main(argv: list[str] | None = None) -> int:
    """Parse --score, in JSON ra stdout hoặc lỗi ra stderr với exit code 0/2."""
    parser = argparse.ArgumentParser(description="Đánh giá điểm từ CLI")
    parser.add_argument("--score", type=float, required=True, help="Điểm từ 0 đến 10")
    args = parser.parse_args(argv)
    try:
        status = status_for_score(args.score)
    except ValueError as error:
        print(f"Lỗi: {error}", file=sys.stderr)
        return 2
    print(json.dumps({"score": args.score, "status": status}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
