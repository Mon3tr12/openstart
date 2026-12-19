from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from . import __version__
from .checks import MAX_SCORE, check_repository
from .models import CheckResult
from .scoring import level_for, next_step, score


def _unit_score(value: str) -> int:
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("必须是 0 到 100 的整数")
    if not 0 <= number <= MAX_SCORE:
        raise argparse.ArgumentTypeError("必须是 0 到 100 的整数")
    return number


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="openstart",
        description="开源启航：检查一个仓库对贡献者的友好程度。",
    )
    parser.add_argument("--version", action="version", version="openstart " + __version__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    check = subparsers.add_parser("check", help="检查一个本地仓库目录")
    check.add_argument("path", nargs="?", default=".", help="仓库根目录，默认当前目录")
    check.add_argument("--json", action="store_true", help="输出机器可读的 JSON")
    check.add_argument(
        "--min-score",
        type=_unit_score,
        default=None,
        metavar="0-100",
        help="低于该分数时返回退出码 1",
    )
    return parser


def _payload(root: Path, results: List[CheckResult]) -> Dict[str, Any]:
    total = score(results)
    return {
        "schema_version": 1,
        "path": str(root.resolve()),
        "score": total,
        "max_score": MAX_SCORE,
        "level": level_for(total),
        "next_step": next_step(results),
        "checks": [
            {
                "key": item.key,
                "title": item.title,
                "weight": item.weight,
                "passed": item.passed,
                "earned": item.earned,
                "message": item.message,
            }
            for item in results
        ],
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command != "check":
        parser.error("未知命令")

    root = Path(args.path)
    if not root.is_dir():
        print("openstart: 仓库路径不存在或不是目录：" + str(root), file=sys.stderr)
        return 2

    results = check_repository(root)
    total = score(results)
    if args.json:
        print(json.dumps(_payload(root, results), ensure_ascii=False, indent=2))
    else:
        for item in results:
            mark = "PASS" if item.passed else "FAIL"
            print(f"[{mark}] {item.title:<25} {item.earned:>2}/{item.weight:<2} {item.message}")
        print(f"Score: {total}/{MAX_SCORE}  Level: {level_for(total)}")
        print("Next: " + next_step(results))

    if args.min_score is not None and total < args.min_score:
        return 1
    return 0

