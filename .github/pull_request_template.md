# Pull Request

## 为什么改

关联 Issue，或说明要解决的问题。

## 改了什么

用两三句话说明核心变化和取舍。

## 如何验证

请贴出命令和结果：

```bash
python -m unittest discover -s tests -v
python -m openstart check . --min-score 90
```

## 自查清单

- [ ] 只改了一个主题，没有提交无关文件
- [ ] 测试通过，并为新规则补充了最小复现样例
- [ ] 文档、模板或 README 已同步更新
- [ ] 没有泄露个人隐私或安全利用细节

## 已知限制

