from __future__ import annotations

from typing import Iterable, List

from .models import CheckResult


def score(results: Iterable[CheckResult]) -> int:
    return sum(result.earned for result in results)


def level_for(total: int) -> str:
    if total >= 90:
        return "contributor-ready"
    if total >= 70:
        return "almost-ready"
    if total >= 50:
        return "getting-started"
    return "needs-work"


def next_step(results: Iterable[CheckResult]) -> str:
    items: List[CheckResult] = list(results)
    if all(item.passed for item in items):
        return "邀请一位同学按 README 完成首次贡献，并记录卡点。"
    failed = [item for item in items if not item.passed]
    priority = max(failed, key=lambda item: item.weight)
    return f"优先补齐 {priority.title}（{priority.weight} 分）：{priority.message}。"

