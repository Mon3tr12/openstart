from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CheckResult:
    """A single heuristic check result.

    ``passed`` is deliberately kept separate from ``message`` so callers can
    render the result as text or JSON without reinterpreting the rule.
    """

    key: str
    title: str
    weight: int
    passed: bool
    message: str

    @property
    def earned(self) -> int:
        return self.weight if self.passed else 0

