# 快速开始

openstart 只需要 Python 3.11 或更高版本，运行期不依赖第三方库。

## 1. 获取代码

```bash
git clone https://github.com/Mon3tr12/openstart.git
cd openstart
```

## 2. 直接运行

```bash
python -m openstart check .
```

在 Windows 上如果 `python` 命令不可用，可以改用 `py -3.11`。本仓库不要求先创建虚拟环境。

想安装 `openstart` 命令，可以执行：

```bash
python -m pip install -e .
openstart check .
```

## 3. 看一个示例

仓库里有一个故意只放了 README 的示例目录：

```bash
python -m openstart check docs/example
```

它只能拿到 README 的 15 分，其余检查会显示缺少什么。这样你可以看到 `FAIL` 行的提示，再对照 [8 项检查表](../README.md#检查什么) 决定先补哪一项。

## 4. 在流水线里使用

```bash
python -m openstart check . --min-score 90
```

低于 90 分时命令返回退出码 1。把这条命令放进 CI，就可以在 README 被误删、许可证丢失或测试文件被移走时及时失败。

### JSON 输出与退出码

需要让脚本读取结果时，在命令后加 `--json`：

```bash
python -m openstart check . --json
```

输出包含 `schema_version`、`path`、`score`、`max_score`、`level`、`next_step` 和 `checks`；每个检查项包含 `key`、`title`、`weight`、`passed`、`earned` 和 `message`。实际输出包含全部 8 个检查项，下面只节选第一个：

```json
{
  "schema_version": 1,
  "path": "/path/to/openstart",
  "score": 100,
  "max_score": 100,
  "level": "contributor-ready",
  "next_step": "邀请一位同学按 README 完成首次贡献，并记录卡点。",
  "checks": [
    {
      "key": "readme",
      "title": "README.md",
      "weight": 15,
      "passed": true,
      "earned": 15,
      "message": "项目说明完整"
    }
  ]
}
```

`--json` 只改变输出格式，评分规则不变。退出码如下：

| 退出码 | 含义 |
| --- | --- |
| `0` | 检查完成，且没有设置 `--min-score`，或者得分达到阈值 |
| `1` | 检查完成，但得分低于 `--min-score` |
| `2` | 仓库路径不存在或不是目录，或者命令行参数无效 |

## 5. 运行测试

```bash
python -m unittest discover -s tests -v
```

预期看到 14 个测试全部通过。如果 `python` 不是 3.11，请先用 `py -3.11` 或你的 3.11 解释器路径替换命令。

## 常见问题

**为什么我的仓库 README 只有一句话却通过了？**

不会。README 需要同时包含项目说明、安装/使用方式和贡献入口，并且长度达到最低要求；一句话通常会在“内容过短”或“缺少…”处失败。

**LICENSE 只有 MIT 三个字算吗？**

不算。检查需要能识别常见许可证文本，建议直接使用 GitHub 或许可证官网提供的完整文本。

**检查会改我的仓库吗？**

不会。openstart 只读取文件、统计结果并打印到终端；`--json` 只改变输出格式。
