from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from openstart.checks import check_repository


COMPLETE_README = """# 示例项目

这是一个用于测试 openstart 的最小示例项目，目标是把仓库是否方便贡献说清楚。

## 安装

使用 Python 3.11，不需要额外的第三方依赖。

## 使用

运行命令 `python -m openstart check .`，查看各项检查结果。

## 贡献

欢迎提交 Issue 和 Pull Request，参与项目改进。
"""

MIT_TEXT = """MIT License

Copyright (c) 2026 Example

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software.
"""

APACHE_TEXT = """Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/
"""


def _write(root: Path, relative: str, content: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _by_key(root: Path):
    return {result.key: result for result in check_repository(root)}


class CheckTests(unittest.TestCase):
    def test_readme_missing_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = _by_key(Path(tmp))["readme"]
            self.assertFalse(result.passed)
            self.assertIn("未找到", result.message)

    def test_empty_readme_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, "README.md", "  \n\t\n")
            result = _by_key(root)["readme"]
            self.assertFalse(result.passed)
            self.assertIn("为空", result.message)

    def test_complete_readme_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, "README.md", COMPLETE_README)
            result = _by_key(root)["readme"]
            self.assertTrue(result.passed)
            self.assertEqual(result.earned, 15)

    def test_license_missing_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = _by_key(Path(tmp))["license"]
            self.assertFalse(result.passed)
            self.assertIn("未找到", result.message)

    def test_empty_license_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, "LICENSE", "\n\n")
            result = _by_key(root)["license"]
            self.assertFalse(result.passed)
            self.assertIn("为空", result.message)

    def test_common_licenses_are_recognized(self):
        for filename, text, expected in (
            ("LICENSE", MIT_TEXT, "MIT License"),
            ("COPYING", APACHE_TEXT, "Apache-2.0"),
        ):
            with self.subTest(expected=expected), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _write(root, filename, text)
                result = _by_key(root)["license"]
                self.assertTrue(result.passed)
                self.assertIn(expected, result.message)

    def test_contributing_requires_pr_and_test_guidance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(
                root,
                "CONTRIBUTING.md",
                "请从 main 建分支，提交 commit，发起 Pull Request，并运行测试。",
            )
            self.assertTrue(_by_key(root)["contributing"].passed)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, "CONTRIBUTING.md", "欢迎直接发邮件联系。")
            result = _by_key(root)["contributing"]
            self.assertFalse(result.passed)
            self.assertIn("缺少", result.message)

    def test_code_of_conduct_requires_reporting_contact(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(
                root,
                "CODE_OF_CONDUCT.md",
                "如遇违规，请通过项目 Issue 联系维护者，或发送邮件至 conduct@example.org 报告。",
            )
            self.assertTrue(_by_key(root)["code_of_conduct"].passed)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, "CODE_OF_CONDUCT.md", "请做一个友善的人。")
            result = _by_key(root)["code_of_conduct"]
            self.assertFalse(result.passed)
            self.assertIn("联系", result.message)


if __name__ == "__main__":
    unittest.main()

