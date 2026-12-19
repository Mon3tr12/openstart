# 更新记录

本项目采用语义化版本号：`MAJOR.MINOR.PATCH`。

## v1.0.0 — 2026-12-17

- 新增 14 个标准库 `unittest` 用例。
- 新增 GitHub Actions 工作流 `.github/workflows/ci.yml`，在 push 和 PR 时运行测试与 `openstart check . --min-score 90`。
- 完成 README、贡献指南、行为准则、安全策略和发布说明。
- 稳定 CLI、JSON 输出和 `--min-score` 阈值退出码。

## v0.2.0 — 2026-12-10

- 新增 README、CONTRIBUTING、CODE_OF_CONDUCT 和 Issue/PR 模板库。
- 新增 4 篇入门教程和 quick-start 文档。
- 新增一个只有 README 的最小示例仓库。

## v0.1.0 — 2026-12-03

- 建立 8 项检查表与 100 分权重。
- 实现 `CheckResult`、检查引擎、评分函数和 `openstart check` CLI 骨架。
- 实现文本输出、JSON 输出与 `--min-score`。
