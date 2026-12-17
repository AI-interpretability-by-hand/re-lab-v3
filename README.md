# V3 · Attributing MLP outputs from GELU to SwiGLU

**从 GELU 到 SwiGLU 的路径归因**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#V3) · Python 3.12 · NumPy 2.3.5

给同一个神经元的两条输入支路分别换值，一次让写入量减少 4，另一次让它增加 3。两条一起换，写入量却减少了 5。少算的 4 从哪里来？

Patching one branch of a neuron lowers its write by four. Patching the other raises it by three. Patching both lowers it by five. Where did the extra four go?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO interaction`。从两个分支同时改变的总效应中减去两个分支各自单独改变的效应。 将 `todo("interaction")` 替换为你的表达式。

Find `# TODO interaction` in `lab.py`. Subtract both single-branch effects from the joint change to obtain the interaction. Replace `todo("interaction")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

为什么改变门控与数值分支的顺序会影响单项归因？

Why does the order of edits affect each branch’s attribution?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
