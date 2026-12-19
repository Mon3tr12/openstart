# openstart（开源启航）

> 给第一次打开仓库的人一条清楚的路。

openstart 是一个只用 Python 标准库编写的小型命令行工具。它用 8 项启发式检查，快速回答一个具体问题：**这个仓库对新的贡献者友好吗？得了多少分？下一步应该补什么？**

它不评判代码质量，也不替代安全审计。它关注的是陌生人在提交第一个 Issue 或 Pull Request 之前，能否看懂项目、找到入口、把本地改动跑起来。

当前版本：**v1.0.0**

## 检查什么

8 项检查合计 100 分：

| 检查项 | 权重 | 通过条件（摘要） |
| --- | ---: | --- |
| README | 15 | 存在且非空，包含项目说明、安装/使用方式、贡献入口 |
| LICENSE | 15 | 存在 LICENSE 或 COPYING，并能识别常见许可证 |
| CONTRIBUTING | 15 | 存在贡献指南，说明分支、提交、PR 与测试要求 |
| CODE_OF_CONDUCT | 10 | 存在行为准则，给出联系或报告方式 |
| Issue / PR 模板 | 10 | 至少有一个 Issue 模板和一个 PR 模板 |
| 文档 | 10 | `docs/` 或文档文件存在，包含快速开始与示例 |
| 单元测试 | 15 | `tests/` 或 `test_*.py` 存在，并能数出测试用例 |
| 持续集成 | 10 | 存在 CI 配置，并包含测试命令 |

每条规则都只回答文件是否存在、内容是否达到最低要求；结果会给出明确的 PASS/FAIL 和一句说明，不会用模糊判断掩盖缺失项。

## 快速开始

要求 Python 3.11 或更高版本，不需要安装运行期第三方依赖。

```bash
git clone https://github.com/Mon3tr12/openstart.git
cd openstart
python -m openstart check .
```

如果已经在本仓库目录中，也可以直接运行：

```bash
python -m openstart check .
```

想使用更短的 `openstart` 命令，可以在仓库根目录执行一次可编辑安装：

```bash
python -m pip install -e .
openstart check .
```

## 示例输出

```text
[PASS] README.md                 15/15 项目说明完整
[PASS] LICENSE                   15/15 检测到 MIT License
[PASS] CONTRIBUTING.md           15/15 贡献指南包含 PR 与测试要求
[PASS] CODE_OF_CONDUCT.md        10/10 行为准则存在
[PASS] issue/ & pull_request/    10/10 模板齐全
[PASS] docs/                     10/10 快速开始与示例存在
[PASS] tests/                    15/15 发现 14 个测试用例
[PASS] .github/workflows/ci.yml 10/10 .github/workflows/ci.yml 包含测试命令
Score: 100/100  Level: contributor-ready
Next: 邀请一位同学按 README 完成首次贡献，并记录卡点。
```

## 用法

检查当前目录：

```bash
python -m openstart check .
```

检查另一个仓库目录：

```bash
python -m openstart check ../some-project
```

输出机器可读 JSON：

```bash
python -m openstart check . --json
```

设置最低分门槛：

```bash
python -m openstart check . --min-score 90
```

当总分低于 `--min-score` 时，命令返回退出码 `1`，适合放进 CI。其他退出码：

| 退出码 | 含义 |
| ---: | --- |
| 0 | 检查完成且达到门槛（未设置门槛时检查完成即返回 0） |
| 1 | 检查完成，但分数低于 `--min-score` |
| 2 | 仓库路径不存在或不是目录 |

JSON 包含 `score`、`max_score`、`level`、`next_step` 和 `checks` 数组；每个检查项包含 `key`、`title`、`weight`、`passed`、`earned`、`message`。

## 分数等级

| 分数 | 等级 |
| ---: | --- |
| 90–100 | `contributor-ready` |
| 70–89 | `almost-ready` |
| 50–69 | `getting-started` |
| 0–49 | `needs-work` |

分数是改进向导，不是贡献者的准入门槛。先补最高权重的失败项，通常能最快改善仓库的贡献体验。

## 在 Python 中使用

```python
from openstart.checks import check_repository
from openstart.scoring import next_step, score

results = check_repository(".")
print(score(results))
print(next_step(results))
```

核心数据结构 `CheckResult` 记录 `key`、`title`、`weight`、`passed` 和 `message`；评分函数只对 `passed` 的结果做加权求和。

## 运行测试

```bash
python -m unittest discover -s tests -v
```

项目有 14 个标准库 `unittest` 用例，覆盖 README/LICENSE 缺失、空文件、许可证识别、贡献指南、行为准则、模板目录、文档、测试发现、CI 配置、JSON 输出和阈值退出码。

## 模板与教程

- [快速开始](docs/quick-start.md)
- [4 篇入门教程](docs/tutorials/)
- [可复制的模板库](templates/)
- [示例仓库：只有 README 的起点](docs/example/)

模板库包含 README、CONTRIBUTING、CODE_OF_CONDUCT、Issue 模板和 PR 模板，直接复制到新项目后按自己的情况修改。教程覆盖 Git 与分支、第一次 PR、许可证与社区治理、评审与发布。

## 项目结构

```text
openstart/
├── openstart/             # 可导入的 Python 包
├── tests/                 # 14 个 unittest 用例
├── docs/                  # 快速开始、4 篇教程与示例
├── templates/             # 可复用模板
├── releases/              # v0.1.0、v0.2.0、v1.0.0 发布说明
├── .github/               # GitHub Issue/PR 模板与 CI 工作流
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── LICENSE
```

## 参与贡献

欢迎提交 Issue 和 Pull Request。开始之前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。每个功能先开 Issue 说明问题和验收标准，分支按 `feat/`、`docs/`、`fix/` 命名，一次只做一件事。

如果发现安全问题，请先阅读 [SECURITY.md](SECURITY.md)，不要在公开 Issue 中贴出利用细节。

## 已知限制

- 规则是启发式的：只能判断文件是否存在、内容是否达到最低要求，不能判断文档质量、许可证兼容性或代码安全。
- 项目尚未接入 GitHub API，不能自动读取 Issue、PR 和贡献者数据，社区活跃度仍是盲区。
- v1.0.0 的权重固定在代码中；未来可以考虑把权重交给配置文件，并增加检查项。

## 许可证

[MIT](LICENSE) © 2026 Mon3tr12
