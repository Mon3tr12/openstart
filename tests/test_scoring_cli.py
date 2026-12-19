from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from openstart.cli import main
from openstart.models import CheckResult
from openstart.scoring import score


README = """# 示例仓库

这是一个用于测试命令行输出和阈值退出码的最小仓库说明文档，包含足够的信息。

## 安装

直接运行即可，不需要安装第三方依赖。

## 使用

运行 `python -m openstart check .`。

## 贡献

欢迎提交 Pull Request。
"""


def _run(argv):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = main(argv)
    return code, output.getvalue()


class ScoringAndCliTests(unittest.TestCase):
    def test_score_is_weighted_sum_of_passed_results(self):
        results = [
            CheckResult("readme", "README.md", 15, True, "ok"),
            CheckResult("license", "LICENSE", 15, False, "missing"),
            CheckResult("templates", "issue/ & pull_request/", 10, True, "ok"),
            CheckResult("ci", ".github/workflows/ci.yml", 10, False, "missing"),
        ]
        self.assertEqual(score(results), 25)
        self.assertEqual(results[0].earned, 15)
        self.assertEqual(results[1].earned, 0)

    def test_cli_json_and_threshold_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(README, encoding="utf-8")

            code, output = _run(["check", str(root), "--json"])
            self.assertEqual(code, 0)
            payload = json.loads(output)
            self.assertEqual(payload["score"], 15)
            self.assertEqual(payload["max_score"], 100)
            self.assertEqual(len(payload["checks"]), 8)
            self.assertTrue(any(item["key"] == "readme" and item["passed"] for item in payload["checks"]))

            code, text = _run(["check", str(root), "--min-score", "90"])
            self.assertEqual(code, 1)
            self.assertIn("Score: 15/100", text)

            code, _ = _run(["check", str(root), "--min-score", "0"])
            self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
