# 路线图与早期验收范围

## M1：规则与 CLI 骨架

- [x] 需求清单：README、许可证、贡献指南、行为准则、Issue/PR 模板、文档、测试、CI。
- [x] 8 项检查与 100 分权重表。
- [x] `CheckResult`、检查函数、评分函数和 CLI 参数。
- [x] 本地可运行 `python -m openstart check .`。

## M2：模板与教程

- [x] README、CONTRIBUTING、CODE_OF_CONDUCT、Issue/PR 模板。
- [x] 4 篇入门教程与 quick-start。
- [x] 只有 README 的最小示例仓库。

## M3：测试、CI 与发布

- [x] 14 个标准库 unittest 用例。
- [x] `.github/workflows/ci.yml` 运行测试和 `--min-score 90` 自检。
- [x] v0.1.0、v0.2.0、v1.0.0 发布说明。

## 后续候选

- [ ] 增加可配置的权重文件。
- [ ] 增加“首次贡献路径”检查。
- [ ] 在获得授权后接入 GitHub API，补充 Issue/PR 响应数据。
- [ ] 邀请两位同学按 README 试用，把卡点转成 Issue。
