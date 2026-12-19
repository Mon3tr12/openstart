from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Optional, Sequence, Tuple

from .models import CheckResult

MAX_SCORE = 100

_README_NAMES = (
    "README.md",
    "README.rst",
    "README.txt",
    "README",
    "readme.md",
    "readme.rst",
    "readme.txt",
)
_LICENSE_NAMES = (
    "LICENSE",
    "LICENSE.md",
    "LICENSE.txt",
    "COPYING",
    "COPYING.md",
    "COPYING.txt",
)
_CONTRIBUTING_NAMES = (
    "CONTRIBUTING.md",
    "CONTRIBUTING.rst",
    "CONTRIBUTING.txt",
    "CONTRIBUTING",
)
_COC_NAMES = (
    "CODE_OF_CONDUCT.md",
    "CODE_OF_CONDUCT.rst",
    "CODE_OF_CONDUCT.txt",
)

CheckFunction = Callable[[Path], Tuple[bool, str]]


@dataclass(frozen=True)
class CheckSpec:
    key: str
    title: str
    weight: int
    run: CheckFunction


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _root_file(root: Path, names: Sequence[str]) -> Optional[Path]:
    wanted = {name.lower() for name in names}
    try:
        children = list(root.iterdir())
    except OSError:
        return None
    for path in children:
        if path.is_file() and path.name.lower() in wanted:
            return path
    return None


def _has_files(directory: Path) -> bool:
    if not directory.is_dir():
        return False
    try:
        return any(path.is_file() for path in directory.rglob("*"))
    except OSError:
        return False


def check_readme(root: Path) -> Tuple[bool, str]:
    path = _root_file(root, _README_NAMES)
    if path is None:
        return False, "未找到 README"
    text = _read(path)
    if not text.strip():
        return False, "README 为空"
    if len(text.strip()) < 60:
        return False, "README 内容过短"
    has_intro = bool(re.search(r"(^#|\b项目\b|\bproject\b|overview|简介)", text, re.I | re.M))
    has_usage = bool(
        re.search(r"(安装|快速开始|快速上手|\b使用\b|\binstall\b|quick\s*start|\busage\b|getting started)", text, re.I)
    )
    has_contribution = bool(re.search(r"(贡献|参与|contribut|pull request|合并请求)", text, re.I))
    if not has_intro:
        return False, "缺少项目说明"
    if not has_usage:
        return False, "缺少安装/使用说明"
    if not has_contribution:
        return False, "缺少贡献入口"
    return True, "项目说明完整"


def detect_license(text: str) -> Optional[str]:
    """Return a display name for common licenses, or None."""

    upper = text.upper()
    if "MIT LICENSE" in upper or "PERMISSION IS HEREBY GRANTED, FREE OF CHARGE" in upper:
        return "MIT License"
    if "APACHE LICENSE" in upper and "VERSION 2.0" in upper:
        return "Apache-2.0"
    if "GNU LESSER GENERAL PUBLIC LICENSE" in upper and "VERSION 3" in upper:
        return "LGPL-3.0"
    if "GNU GENERAL PUBLIC LICENSE" in upper and "VERSION 3" in upper:
        return "GPL-3.0"
    if "GNU GENERAL PUBLIC LICENSE" in upper and "VERSION 2" in upper:
        return "GPL-2.0"
    if "MOZILLA PUBLIC LICENSE" in upper and "2.0" in upper:
        return "MPL-2.0"
    if "BSD 3-CLAUSE" in upper or ("REDISTRIBUTION AND USE IN SOURCE AND BINARY FORMS" in upper and "NEITHER THE NAME" in upper):
        return "BSD-3-Clause"
    if "BSD 2-CLAUSE" in upper or "REDISTRIBUTION AND USE IN SOURCE AND BINARY FORMS" in upper:
        return "BSD-2-Clause"
    return None


def check_license(root: Path) -> Tuple[bool, str]:
    path = _root_file(root, _LICENSE_NAMES)
    if path is None:
        return False, "未找到 LICENSE 或 COPYING"
    text = _read(path)
    if not text.strip():
        return False, "LICENSE 文件为空"
    detected = detect_license(text)
    if detected is None:
        return False, "未识别常见许可证类型"
    return True, "检测到 " + detected


def check_contributing(root: Path) -> Tuple[bool, str]:
    path = _root_file(root, _CONTRIBUTING_NAMES)
    if path is None:
        return False, "未找到 CONTRIBUTING"
    text = _read(path)
    if not text.strip():
        return False, "贡献指南为空"
    requirements = (
        ("分支", r"分支|\bbranch\b"),
        ("提交", r"提交|\bcommit\b"),
        ("PR", r"\bPR\b|pull request|合并请求"),
        ("测试", r"测试|\btest\b"),
    )
    missing = [name for name, pattern in requirements if not re.search(pattern, text, re.I)]
    if missing:
        return False, "缺少" + "、".join(missing) + "要求"
    return True, "贡献指南包含 PR 与测试要求"


def check_code_of_conduct(root: Path) -> Tuple[bool, str]:
    path = _root_file(root, _COC_NAMES)
    if path is None:
        return False, "未找到 CODE_OF_CONDUCT"
    text = _read(path)
    if not text.strip():
        return False, "行为准则为空"
    if not re.search(r"联系|contact|报告|report|举报|邮箱|email|@", text, re.I):
        return False, "缺少联系或报告方式"
    return True, "行为准则存在"


def _has_issue_template(root: Path) -> bool:
    if _has_files(root / ".gitcode" / "ISSUE_TEMPLATE"):
        return True
    if _has_files(root / ".github" / "ISSUE_TEMPLATE"):
        return True
    for relative in (
        ".gitcode/ISSUE_TEMPLATE.md",
        ".github/ISSUE_TEMPLATE.md",
        "issue",
    ):
        path = root / relative
        if path.is_file() or _has_files(path):
            return True
    return False


def _has_pr_template(root: Path) -> bool:
    for relative in (
        ".gitcode/PULL_REQUEST_TEMPLATE.md",
        ".gitcode/pull_request_template.md",
        ".gitcode/PULL_REQUEST_TEMPLATE",
        ".github/pull_request_template.md",
        ".github/PULL_REQUEST_TEMPLATE.md",
        ".github/PULL_REQUEST_TEMPLATE",
        "pull_request",
        "PULL_REQUEST_TEMPLATE.md",
    ):
        path = root / relative
        if path.is_file() or _has_files(path):
            return True
    return False


def check_templates(root: Path) -> Tuple[bool, str]:
    has_issue = _has_issue_template(root)
    has_pr = _has_pr_template(root)
    if has_issue and has_pr:
        return True, "模板齐全"
    if not has_issue and not has_pr:
        return False, "缺少 Issue 与 PR 模板"
    if not has_issue:
        return False, "缺少 Issue 模板"
    return False, "缺少 PR 模板"


def check_docs(root: Path) -> Tuple[bool, str]:
    paths: List[Path] = []
    docs_dir = root / "docs"
    if docs_dir.is_dir():
        try:
            paths.extend(
                path
                for path in docs_dir.rglob("*")
                if path.is_file() and path.suffix.lower() in (".md", ".rst", ".txt")
            )
        except OSError:
            pass
    for name in ("docs.md", "DOCUMENTATION.md", "documentation.md"):
        path = root / name
        if path.is_file():
            paths.append(path)
    if not paths:
        return False, "未找到 docs/ 或文档文件"
    combined = "\n".join(_read(path) for path in paths)
    if not re.search(r"快速开始|快速上手|quick\s*start|getting started", combined, re.I):
        return False, "缺少快速开始"
    if not re.search(r"示例|例子|样例|\bexample\b", combined, re.I):
        return False, "缺少示例"
    return True, "快速开始与示例存在"


def _test_case_count(root: Path) -> Tuple[int, int]:
    candidates = set()
    tests_dir = root / "tests"
    if tests_dir.is_dir():
        candidates.update(tests_dir.rglob("test_*.py"))
    candidates.update(root.glob("test_*.py"))
    pattern = re.compile(r"^\s*def\s+test_[A-Za-z0-9_]*\s*\(", re.MULTILINE)
    count = 0
    for path in candidates:
        if path.is_file():
            count += len(pattern.findall(_read(path)))
    return len([path for path in candidates if path.is_file()]), count


def check_tests(root: Path) -> Tuple[bool, str]:
    files, count = _test_case_count(root)
    if files == 0:
        return False, "未找到 tests/ 或 test_*.py"
    if count == 0:
        return False, "未发现测试用例"
    return True, f"发现 {count} 个测试用例"


_TEST_COMMAND = re.compile(
    r"python[0-9.]*\s+-m\s+unittest|\bunittest\b|\bpytest\b|npm\s+test|"
    r"yarn\s+test|pnpm\s+test|go\s+test|cargo\s+test|mvn\s+test|dotnet\s+test",
    re.I,
)


def _ci_files(root: Path) -> List[Path]:
    candidates: List[Path] = []
    for relative in (".gitcode/workflows", ".github/workflows"):
        directory = root / relative
        if directory.is_dir():
            for suffix in ("*.yml", "*.yaml"):
                candidates.extend(directory.glob(suffix))
    for name in ("ci.yml", "ci.yaml", ".gitlab-ci.yml"):
        path = root / name
        if path.is_file():
            candidates.append(path)
    seen = set()
    unique: List[Path] = []
    for path in candidates:
        key = str(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def check_ci(root: Path) -> Tuple[bool, str]:
    candidates = _ci_files(root)
    if not candidates:
        return False, "未找到 CI 配置"
    for path in candidates:
        if _TEST_COMMAND.search(_read(path)):
            try:
                relative = path.relative_to(root).as_posix()
            except ValueError:
                relative = path.name
            return True, relative + " 包含测试命令"
    return False, "CI 配置未包含测试命令"


CHECK_SPECS = (
    CheckSpec("readme", "README.md", 15, check_readme),
    CheckSpec("license", "LICENSE", 15, check_license),
    CheckSpec("contributing", "CONTRIBUTING.md", 15, check_contributing),
    CheckSpec("code_of_conduct", "CODE_OF_CONDUCT.md", 10, check_code_of_conduct),
    CheckSpec("templates", "issue/ & pull_request/", 10, check_templates),
    CheckSpec("docs", "docs/", 10, check_docs),
    CheckSpec("tests", "tests/", 15, check_tests),
    CheckSpec("ci", ".github/workflows/ci.yml", 10, check_ci),
)


def check_repository(root: Path) -> List[CheckResult]:
    """Run all checks against *root* and return them in display order."""

    root = Path(root)
    if not root.is_dir():
        raise NotADirectoryError(str(root))
    results: List[CheckResult] = []
    for spec in CHECK_SPECS:
        passed, message = spec.run(root)
        results.append(
            CheckResult(
                key=spec.key,
                title=spec.title,
                weight=spec.weight,
                passed=passed,
                message=message,
            )
        )
    return results
