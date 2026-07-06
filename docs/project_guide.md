# D2L 实践工程说明

这份文档说明本项目每个目录的用途，以及一次完整学习应该怎样推进。它是项目的操作手册；真正的学习记录放在 `notes/`，可运行代码放在 `notebooks/` 和 `labs/`。

## 目录说明

| 路径 | 用途 | 什么时候使用 |
| --- | --- | --- |
| `README.md` | 项目入口和快速启动命令。 | 刚打开项目、忘记怎么启动环境时先看它。 |
| `environment.yml` | Conda 环境定义，负责 Python、Jupyter、NumPy、Matplotlib、Pandas、scikit-learn 等基础包。 | 第一次配置环境，或以后重建 `d2l-practice` 环境时使用。 |
| `scripts/` | 自动化脚本。 | 安装补充依赖、验证环境、验证章节任务包时使用。 |
| `scripts/bootstrap_environment.sh` | 安装 PyTorch、torchvision、D2L，并注册 Jupyter kernel。 | `conda env create -f environment.yml` 之后运行。 |
| `scripts/verify_environment.py` | 检查关键包是否能导入，并跑一个最小张量和自动微分测试。 | 每次环境升级、换电脑、排查 notebook 报错前先运行。 |
| `notebooks/` | 章节主线 notebook。 | 跟着 D2L 教材跑代码、改参数、观察输出时使用。 |
| `notebooks/02_preliminaries/` | 第 2 章预备知识的 notebook。 | 当前第一站，学习张量、广播和自动微分。 |
| `labs/` | 脱离教材的小实验脚本。 | 验证自己是否真的能离开书本复现核心概念。 |
| `labs/02_preliminaries/` | 第 2 章预备知识的小实验。 | 跑 `tensor_autograd_lab.py`，验证形状、广播、梯度和故意犯错记录。 |
| `notes/` | Obsidian 友好的 Markdown 学习笔记。 | 每次学习结束后写复盘，下一次从这里恢复现场。 |
| `notes/learning_roadmap.md` | 非周期学习路线。 | 不知道下一章做什么时看它。 |
| `notes/02_preliminaries.md` | 第 2 章预备知识复盘。 | 学完或中断第 2 章时更新它。 |
| `docs/` | 项目说明、方法论、参考资料索引。 | 写长期稳定的项目文档，不放个人学习复盘。 |
| `docs/references/` | 外部资料来源和安装说明。 | 需要回看 D2L 官方仓库、在线教材、安装策略时使用。 |
| `data/` | 数据集缓存目录，不提交 Git。 | 下载小数据集或保存临时数据时使用。 |
| `checkpoints/` | 模型权重和训练中间结果，不提交 Git。 | 后面训练模型、保存权重、保留临时输出时使用。 |
| `.gitignore` | Git 忽略规则。 | 确保数据、权重、缓存和临时文件不被误提交。 |

## 学习步骤

### 1. 启动环境

第一次配置：

```bash
cd /Users/freechar/application-data/code/Dive-into-Deep-Learning
conda env create -f environment.yml
conda activate d2l-practice
./scripts/bootstrap_environment.sh
python scripts/verify_environment.py
```

以后继续学习：

```bash
cd /Users/freechar/application-data/code/Dive-into-Deep-Learning
conda activate d2l-practice
python scripts/verify_environment.py
jupyter notebook
```

### 2. 进入当前章节任务包

当前从预备知识开始：

```text
notebooks/02_preliminaries/tensor_autograd.ipynb
labs/02_preliminaries/tensor_autograd_lab.py
notes/02_preliminaries.md
```

打开 notebook 后，先从头到尾运行一遍，确认每个单元都能执行。

### 3. 跑通教材代码

在 `notebooks/` 里完成主线学习：

1. 先原样运行。
2. 看每个张量的 `shape`。
3. 对关键变量做一次小改动。
4. 记录输出为什么变了。

这个阶段不要急着追求完整背诵公式，先确保代码真的跑过、输出真的看过。

### 4. 做一个脱离教材的小实验

在 `labs/` 里运行对应脚本：

```bash
python labs/02_preliminaries/tensor_autograd_lab.py
```

小实验的目的不是写很多代码，而是确认你能离开教材完成同一个核心动作。比如当前任务包要能做到：

- 自己创建张量并解释形状。
- 自己构造广播例子。
- 自己写一个自动微分例子。
- 故意制造一次维度错误，再修复它。

### 5. 写 Obsidian 复盘

每次结束前更新 `notes/` 下对应章节笔记。固定写四块：

```markdown
## 我能解释什么

## 我跑通了什么

## 我卡住了什么

## 下一步
```

复盘不求长，但要能让下一次学习时快速接上。尤其要保留错误信息、修复方法和下一步命令。

### 6. 做本地验证

每个任务包结束前至少运行：

```bash
python scripts/verify_environment.py
python labs/02_preliminaries/tensor_autograd_lab.py
jupyter nbconvert --to notebook --execute notebooks/02_preliminaries/tensor_autograd.ipynb --output /tmp/d2l_tensor_autograd_verified.ipynb
```

如果三条都通过，说明当前任务包不是只看过，而是能在本地重新执行。

## 每章完成标准

一个章节任务包完成，需要满足以下条件：

- `notebooks/` 里至少有一个从干净内核可执行的 notebook。
- `labs/` 里至少有一个脱离教材的小实验。
- `notes/` 里有一篇可在 Obsidian 阅读的复盘。
- 至少保留一次真实错误或困惑，以及修复/理解过程。
- 有明确的下一步，不把学习停在“下次再说”。

## 下一章怎么开

开新章节时按同样结构创建：

```text
notebooks/<chapter_name>/
labs/<chapter_name>/
notes/<chapter_name>.md
```

例如线性回归可以使用：

```text
notebooks/03_linear/linear_regression.ipynb
labs/03_linear/linear_regression_from_scratch.py
notes/03_linear.md
```

学习顺序参考 `notes/learning_roadmap.md`。每次只推进一个章节任务包，完成后再决定下一包。
