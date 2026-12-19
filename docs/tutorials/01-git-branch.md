# 01 Git 与分支：先把改动放进一个安全的空间

## 三个地方

Git 把一次修改分成三个地方：

1. **工作区**：你正在编辑的文件。
2. **暂存区**：准备放进下一次 commit 的改动。
3. **仓库历史**：已经用 commit 保存的改动。

提交前用 `git status` 看清哪些文件被改了，用 `git diff` 检查具体内容，再把需要的文件放进暂存区。

## 为什么先建分支

`main` 是项目默认分支。直接在上面改，容易把无关修改混在一起；如果出问题，回退也更麻烦。新建分支相当于把这次任务放在一个独立空间里，做完再通过 Pull Request 合并回去。

从 `main` 建分支：

```bash
git switch main
git pull
git switch -c feat/add-example
```

如果旧版 Git 没有 `switch`，可以使用 `git checkout -b feat/add-example`。

## 一次小而清楚的提交

```bash
git status
git diff
git add README.md
git commit -m "docs: clarify quick start"
```

好的提交信息说明“做了什么”，不要只写 `update`、`fix bug` 这类没有上下文的话。一个提交只做一件事，会让 review 更容易。

## 常用查看命令

```bash
git status
git log --oneline --decorate -5
git branch
```

练习：从 `main` 建一个 `docs/learn-git` 分支，只修改一个文档里的一个句子，提交后用 `git log -1 --stat` 查看这次提交，再切回 `main`。

