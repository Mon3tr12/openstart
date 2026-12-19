from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from openstart.checks import check_repository


def _write(root: Path, relative: str, content: str = "x") -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _by_key(root: Path):
    return {result.key: result for result in check_repository(root)}


class FeatureCheckTests(unittest.TestCase):
    def test_templates_found_in_common_layouts(self):
        for layout in (".gitcode", "top-level", "github"):
            with self.subTest(layout=layout), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                if layout == ".gitcode":
                    _write(root, ".gitcode/ISSUE_TEMPLATE/bug_report.md")
                    _write(root, ".gitcode/PULL_REQUEST_TEMPLATE.md")
                elif layout == "top-level":
                    _write(root, "issue/bug_report.md")
                    _write(root, "pull_request/PULL_REQUEST_TEMPLATE.md")
                else:
                    _write(root, ".github/ISSUE_TEMPLATE/feature_request.md")
                    _write(root, ".github/pull_request_template.md")
                result = _by_key(root)["templates"]
                self.assertTrue(result.passed, result.message)
                self.assertEqual(result.earned, 10)

    def test_docs_requires_quick_start_and_example(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, "docs/quick-start.md", "# 快速开始\n\n下面是示例，运行 openstart check . 即可。")
            self.assertTrue(_by_key(root)["docs"].passed)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, "docs/notes.md", "这里只有一点零散的说明。")
            result = _by_key(root)["docs"]
            self.assertFalse(result.passed)
            self.assertIn("快速开始", result.message)

        with tempfile.TemporaryDirectory() as tmp:
            result = _by_key(Path(tmp))["docs"]
            self.assertFalse(result.passed)
            self.assertIn("未找到", result.message)

    def test_tests_check_counts_unittest_methods(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(
                root,
                "tests/test_sample.py",
                "import unittest\n"
                "class Sample(unittest.TestCase):\n"
                "    def test_first(self):\n"
                "        self.assertTrue(True)\n"
                "    def test_second(self):\n"
                "        self.assertTrue(True)\n",
            )
            result = _by_key(root)["tests"]
            self.assertTrue(result.passed)
            self.assertIn("发现 2 个测试用例", result.message)
            self.assertEqual(result.earned, 15)

        with tempfile.TemporaryDirectory() as tmp:
            result = _by_key(Path(tmp))["tests"]
            self.assertFalse(result.passed)
            self.assertIn("未找到", result.message)

    def test_ci_check_requires_test_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(
                root,
                ".github/workflows/ci.yml",
                "jobs:\n  test:\n    steps:\n      - run: python -m unittest discover\n",
            )
            result = _by_key(root)["ci"]
            self.assertTrue(result.passed)
            self.assertIn(".github/workflows/ci.yml", result.message)
            self.assertEqual(result.earned, 10)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root, ".github/workflows/ci.yml", "jobs:\n  build:\n    steps:\n      - run: echo hello\n")
            result = _by_key(root)["ci"]
            self.assertFalse(result.passed)
            self.assertIn("未包含测试命令", result.message)

        with tempfile.TemporaryDirectory() as tmp:
            result = _by_key(Path(tmp))["ci"]
            self.assertFalse(result.passed)
            self.assertIn("未找到", result.message)


if __name__ == "__main__":
    unittest.main()
