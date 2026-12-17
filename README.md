# 16 · Decomposing a refusal score into features

**把拒答分数分解到特征上**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#16) · Python 3.12 · Standard library · 标准库

档案助手读到「文件尚未开放」。它在一个拒答方向上的得分为 1.1。把贡献最大的特征拿掉，得分变成 −0.1，回答的两个候选词却保持原来的分差。这两个结果如何同时成立？

An archive assistant reads “This file is still sealed.” Removing one feature moves its refusal score from 1.1 to −0.1. The logit gap between two candidate replies stays exactly the same. How can both observations hold?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO term`。把特征激活 z 乘上解码向量 v 在方向 r 上的有符号投影。 将 `todo("term")` 替换为你的表达式。

Find `# TODO term` in `lab.py`. Multiply activation z by the signed projection of decoder v along r. Replace `todo("term")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

哪一项投影很大，删去后分差却不变？

Which large projected term leaves the margin unchanged when removed?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
