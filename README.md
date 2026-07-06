# Dive into Deep Learning 实践工程

这是一个围绕《动手学深度学习》建立的实践型学习仓库。目标不是收藏教材代码，而是把每一章变成可运行、可复盘、可继续推进的任务包。

## 快速开始

更完整的目录说明和学习步骤见 [docs/project_guide.md](docs/project_guide.md)。

```bash
conda env create -f environment.yml
conda activate d2l-practice
./scripts/bootstrap_environment.sh
python -m ipykernel install --user --name d2l-practice --display-name "Python (d2l-practice)"
python scripts/verify_environment.py
jupyter notebook
```

打开第一个任务包：

```text
notebooks/02_preliminaries/tensor_autograd.ipynb
```

## 学习循环

每个章节任务包都按同一个顺序推进：

1. 跑通教材对应代码。
2. 改一个变量或张量形状，观察结果。
3. 脱离教材写一个小实验。
4. 记录一次错误和修复。
5. 写 5-10 行自己的解释。

## 目录

- `notebooks/`: 每章可执行 notebook。
- `labs/`: 脱离教材的小实验脚本。
- `notes/`: Obsidian 友好的学习复盘。
- `scripts/`: 环境和任务包验证脚本。
- `docs/references/`: 教材来源、安装说明和外部参考。
- `data/`: 数据缓存，不进 Git。
- `checkpoints/`: 模型权重和临时输出，不进 Git。

## 当前任务包

第一包是 `02_preliminaries`，目标是理解并跑通三件事：

- 张量维度和索引。
- 广播机制。
- 自动微分和梯度追踪。

验证命令：

```bash
conda activate d2l-practice
python scripts/verify_environment.py
python labs/02_preliminaries/tensor_autograd_lab.py
jupyter nbconvert --to notebook --execute notebooks/02_preliminaries/tensor_autograd.ipynb --output /tmp/d2l_tensor_autograd_verified.ipynb
```
