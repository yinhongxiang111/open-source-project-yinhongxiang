"""命令行入口：python -m grade_tracker [--file 成绩.csv] [--pass-line 60]。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import ScoreBook


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="grade_tracker", description="成绩统计小工具")
    parser.add_argument("--file", help="从 CSV 文件导入成绩（包含 name,score 两列）")
    parser.add_argument("--pass-line", type=int, default=60, help="及格线，默认 60")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    book = ScoreBook(pass_line=args.pass_line)
    if args.file:
        path = Path(args.file)
        if not path.exists():
            print(f"文件不存在：{path}", file=sys.stderr)
            return 1
        book.load_csv(path)
    print(f"人数：{len(book)}")
    print(f"平均分：{book.average():.2f}")
    print(f"最高分：{book.highest():.2f}")
    print(f"最低分：{book.lowest():.2f}")
    print(f"及格率：{book.pass_rate() * 100:.2f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
