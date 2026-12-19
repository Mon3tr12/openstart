# 参与贡献 openstart

感谢你愿意让 openstart 更可靠、更容易使用。无论是改文档、补检查规则、修 bug 还是提建议，都请先读这份指南。

## 开始之前

- 先搜索已有 Issue，避免重复。
- 新功能或行为变化请先开一个 Issue，写清要解决的问题和验收标准。
- 一个 Issue 最好对应一个可验证的小改动，不要把无关修改混在一起。

## 分支与提交

1. 从 `main` 创建分支。
2. 分支按类型命名：`feat/检查规则`、`fix/json-output`、`docs/quick-start`。
3. 一次提交只做一件事，提交信息使用清晰的动词和范围，例如 `feat: add CODE_OF_CONDUCT check`。
4. 提交前查看 `git diff`，不要提交缓存、个人配置或无关文件。

```bash
git switch -c feat/example-check
git add .
git commit -m "feat: add example check"
```

## 测试要求

修改检查规则时，请至少增加一个最小复现样例，并运行：

```bash
python -m unittest discover -s tests -v
python -m openstart check . --min-score 90
```

如果测试发现数量发生变化，请同步更新 [README.md](README.md) 中“运行测试”的说明。

## 发起 Pull Request

推送分支后，在 GitHub 发起 Pull Request，并在描述中回答：

1. **为什么改**：关联的 Issue 或要解决的问题。
2. **改了什么**：用两三句话说清核心变化。
3. **如何验证**：运行了哪些测试命令、看到什么结果；涉及界面的改动请附截图或最小输出。
4. 自查清单：只改一个主题、测试通过、没有敏感信息、文档已同步。

PR 描述请使用仓库的 [PR 模板](.github/pull_request_template.md)。维护者可能会请小步修改；请在同一分支补充提交，不需要重新开 PR。

## 代码风格

- 仅使用 Python 3.11 标准库，不引入新的运行期依赖。
- 检查函数只返回 `(passed, message)`，不要在输出层重复判断规则。
- 说明文字尽量短而具体，告诉用户缺了什么、下一步补哪里。
- 新增检查项时，同时更新权重表、README、测试和 JSON 示例。

## 评审与合并

维护者会检查：问题是否清楚、规则是否有误报、测试是否覆盖、文档是否同步。通过测试和评审后，PR 由维护者合并；如果 CI 失败，请先修复再请求再次评审。

## 行为准则

参与本项目即表示同意遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。有疑问可以在 Issue 中提出，我们会尽量给出可执行的下一步。
