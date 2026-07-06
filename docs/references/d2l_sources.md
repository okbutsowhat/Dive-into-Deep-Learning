# D2L Sources

- 中文项目仓库: https://github.com/d2l-ai/d2l-zh
- 中文在线教材: https://zh.d2l.ai/
- 安装说明: https://zh.d2l.ai/chapter_installation/index.html

本项目默认走 PyTorch 路线。官方 D2L 中文 2.0 安装页使用 Python 3.9、PyTorch 1.12.0、torchvision 0.13.0 和 d2l 0.17.6；本仓库先按这个组合固定，降低教材代码复现成本。

Apple Silicon 上直接 `pip install d2l==0.17.6` 可能会拉取旧版 pandas/matplotlib 并进入源码构建。这里采用两段式安装：

1. `environment.yml` 用 Conda 安装 Python 3.9、Jupyter 和科学计算二进制包。
2. `scripts/bootstrap_environment.sh` 安装 PyTorch 1.12.0、torchvision 0.13.0，并用 `pip install --no-deps d2l==0.17.6` 安装 D2L 包本体。

后续如果学习目标转为作品集或研究复现，可以新建第二套环境升级 PyTorch，而不是直接改动 `d2l-practice`。
