# 项目 ①｜NumPy 线性回归训练器

这是专栏的第一个交付型项目。它不是新课，而是把第 08 课那套训练循环装成一个能交工的小软件，交付三件套：训练代码、Loss 曲线、预测结果。

项目分三份文件，各管一件事：`trainer.py` 是训练器，只负责算，不打印。`run_training.py` 是入口，装配训练、写参数、画曲线。`predict.py` 是预测器，只读参数文件，绝不重新训练。训练和预测彻底分离，是这个项目的题眼。

## 环境

本机验收基线：Windows 11，Python 3.13.3，NumPy 2.5.5，matplotlib 3.11.2。在本目录下建虚拟环境并装包：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install numpy==2.5.5 matplotlib==3.11.2
python -c "import numpy, matplotlib; print(numpy.__version__, matplotlib.__version__)"
```

macOS / Linux 请按 Python venv 教程里对应系统的写法激活，本项目仅在 Windows 实测。

## 目录结构

```text
projects/P01/
├── .venv/                 # 本地虚拟环境，不用提交
├── data/
│   └── house_prices.csv
├── output/                # 脚本生成，可以删掉重跑
│   ├── loss_curve.png
│   └── predictions.txt
├── trainer.py             # 训练器：纯函数库
├── run_training.py        # 入口：训练并落盘
├── predict.py             # 预测：只读参数
├── model_params.txt       # 训练产物：两行参数
└── README.md
```

## 运行顺序

先训练，再预测：

```powershell
.venv\Scripts\python.exe run_training.py
.venv\Scripts\python.exe predict.py
```

`run_training.py` 会打印起点行和终点行，把参数写进根目录的 `model_params.txt`，再画一张双对数的损失曲线到 `output/loss_curve.png`。`predict.py` 读那份参数文件，打印 8 套训练房和 3 个新样本的预测，并把结果写进 `output/predictions.txt`。两段都可以从任意目录用绝对路径运行。

## 产物说明

- `model_params.txt`：两行纯文本，`w = 2.540130` 和 `b = 35.160451`，用记事本就能打开核对。
- `output/loss_curve.png`：横轴步数、纵轴损失，都取对数。前段陡降、中间平台、后段长尾三段可读，停止点有标注，初始损失写在标注里。
- `output/predictions.txt`：英文表头 `area/predict/actual/diff`，下面 11 行。前 8 行是训练集，后 3 行是新样本，新样本的实际值和差填 `-`。

## 换一组数据

把 `data/house_prices.csv` 换成自己的两列文件，列名保持 `area,price`，第一行是表头。如果文件名或位置变了，改 `run_training.py` 和 `predict.py` 里那一行 `DATA = ...`。代码里没有命令行参数，改常量最省事。

## 验收清单

交作业前逐项勾，每一项都能在终端或文件里指认。

- [ ] `run_training.py` 退出码 0，打印起点行 `w0 = 0.125730`、`b0 = -0.132105`、`MSE0 = 72169.5757`
- [ ] 终点行打印 `停在第 237413 步：w = 2.540130，b = 35.160451，MSE = 15.015335`
- [ ] 根目录有 `model_params.txt`，两行，六位小数
- [ ] `output/loss_curve.png` 存在，双对数，三段可读，停止点有标注
- [ ] `predict.py` 退出码 0，11 个预测值与讲义一致，平均绝对误差 3.0597 万元
- [ ] `output/predictions.txt` 有英文表头，11 行，新样本的实际值和差是 `-`
- [ ] 删掉 `output/` 后，跑 `run_training.py` 重建曲线，再跑 `predict.py` 重建预测文件
- [ ] 删掉 `model_params.txt` 再跑 `predict.py`，打印“还没有参数文件，请先运行 run_training.py 完成训练”
- [ ] 把 `model_params.txt` 里的六位小数读回后，11 个预测值不变。核对命令（在 P01 目录下）：`$a = Get-FileHash output/predictions.txt; .venv\Scripts\python.exe predict.py; $b = Get-FileHash output/predictions.txt; $a.Hash -eq $b.Hash` 应输出 `True`

## 免责提示

本项目的房价数据是虚构教学数据，预测值只用于演示训练与预测的分离，不代表任何真实市场判断。
