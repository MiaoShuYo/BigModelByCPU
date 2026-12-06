# L05 教学代码｜线性回归：让模型进行预测

本目录是第 05 课的三段示例代码与数据文件，配合 `course/L05/lecture.md` 使用。这一课把 `y = wx + b` 正式写成一个函数，人手动换参数看预测怎么变，最后把点和线画在一张图里。**本课不训练模型**，模型怎么自己变好是后面三课的事。

## 环境要求

- Python 3.12 及以上（本目录在 Python 3.13.3 上实测）。
- 依赖：标准库 + NumPy + matplotlib。
- 不需要 GPU，不需要联网运行。

## 安装

在本目录下建虚拟环境并装包：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install numpy matplotlib
python -c "import numpy, matplotlib; print(numpy.__version__, matplotlib.__version__)"
```

macOS / Linux 把激活命令换成 `source .venv/bin/activate`，`python` 换成 `python3`。最后一行会打印两个包的版本号，各自机器可能不同。

## 目录结构

```text
projects/L05/
├── .venv/                 # 本地虚拟环境，不用提交
├── data/
│   └── house_prices.csv
├── output/
│   └── model_line.png     # step3 生成的图
├── step1_model.py
├── step2_manual_tune.py
├── step3_plot_line.py
└── README.md
```

## 运行方法

三段脚本各自独立，依次运行：

```powershell
.venv\Scripts\python.exe step1_model.py
.venv\Scripts\python.exe step2_manual_tune.py
.venv\Scripts\python.exe step3_plot_line.py
```

`step3_plot_line.py` 会把图画到 `output/model_line.png`，脚本自己建 `output/` 目录，从其它目录运行也能存对地方。

## 数据文件

`data/house_prices.csv` 与第 02、03 课同一批 8 套虚构房子，两列：`area`（面积，平米）、`price`（成交价，万元）。第一行是表头，文件以 UTF-8 保存。

## 预期输出

本机用 NumPy 2.5.5 + matplotlib 3.11.2 跑出的完整输出如下。

`step1_model.py`：

```text
面积 shape：(8, 1)，价格 shape：(8, 1)
w 的 shape：(1, 1)，预测的 shape：(8, 1)
8 个预测：
[[172.5]
 [185. ]
 [215. ]
 [255. ]
 [272.5]
 [297.5]
 [355. ]
 [385. ]]
手算第一套：2.5 × 55 + 35 = 172.5
数组第一行：172.5
```

`step2_manual_tune.py`：

```text
w = 2.5，b = 35.0（第 01 课手调出来的老朋友，三组里最贴）
  面积 55 → 预测 172.5，实际 172，误差 +0.5
  面积 60 → 预测 185.0，实际 188，误差 -3.0
  面积 72 → 预测 215.0，实际 219，误差 -4.0
  面积 88 → 预测 255.0，实际 262，误差 -7.0
  面积 95 → 预测 272.5，实际 280，误差 -7.5
  面积 105 → 预测 297.5，实际 301，误差 -3.5
  面积 128 → 预测 355.0，实际 352，误差 +3.0
  面积 140 → 预测 385.0，实际 395，误差 -10.0

w = 2.0，b = 20.0（斜率偏小、截距也小，整体低估）
  面积 55 → 预测 130.0，实际 172，误差 -42.0
  面积 60 → 预测 140.0，实际 188，误差 -48.0
  面积 72 → 预测 164.0，实际 219，误差 -55.0
  面积 88 → 预测 196.0，实际 262，误差 -66.0
  面积 95 → 预测 210.0，实际 280，误差 -70.0
  面积 105 → 预测 230.0，实际 301，误差 -71.0
  面积 128 → 预测 276.0，实际 352，误差 -76.0
  面积 140 → 预测 300.0，实际 395，误差 -95.0

w = 3.2，b = 0.0（斜率偏大，一路高估，大的那几套差得最远）
  面积 55 → 预测 176.0，实际 172，误差 +4.0
  面积 60 → 预测 192.0，实际 188，误差 +4.0
  面积 72 → 预测 230.4，实际 219，误差 +11.4
  面积 88 → 预测 281.6，实际 262，误差 +19.6
  面积 95 → 预测 304.0，实际 280，误差 +24.0
  面积 105 → 预测 336.0，实际 301，误差 +35.0
  面积 128 → 预测 409.6，实际 352，误差 +57.6
  面积 140 → 预测 448.0，实际 395，误差 +53.0

w = 2.92，b = 0.0（有依据的起点：第 02 课的每平米均价，b 取 0）
  面积 55 → 预测 160.6，实际 172，误差 -11.4
  面积 60 → 预测 175.2，实际 188，误差 -12.8
  面积 72 → 预测 210.2，实际 219，误差 -8.8
  面积 88 → 预测 257.0，实际 262，误差 -5.0
  面积 95 → 预测 277.4，实际 280，误差 -2.6
  面积 105 → 预测 306.6，实际 301，误差 +5.6
  面积 128 → 预测 373.8，实际 352，误差 +21.8
  面积 140 → 预测 408.8，实际 395，误差 +13.8
```

`step3_plot_line.py`：

```text
模型线：y = 2.5x + 35
图已经保存到 D:\Project\大模型悬链CPU\projects\L05\output\model_line.png
```

路径里的目录会随你的放法不同，关键是最后生成了 `model_line.png`。

## 关于那张图

`output/model_line.png` 画的是 8 个成交记录散点，加一条红色的模型直线 `y = 2.5x + 35`。直线用两个点确定：x=50 时 y=160，x=145 时 y=397.5。图内所有文字都是英文（`house sales`、`y = 2.5x + 35`、`area (square meters)`、`price (10k yuan)`），因为 matplotlib 默认字体不含中文。脚本里 `matplotlib.use("Agg")` 写在 `import matplotlib.pyplot` 之前，图只用 `fig.savefig(...)` 保存，不用 `show()`。

## 三个容易踩的坑

- `areas @ 2.5` 会直接抛 `ValueError`，`@` 的右边不能是普通数字，要写成 `np.array([[2.5]])`。
- `np.array([2.5])` 是 `(1,)`，参与 `@` 后结果会降成 `(8,)`，和 `(8,1)` 的实际价格对不上，拿到结果先打印 `shape`。
- `savefig` 存到不存在的目录会抛 `FileNotFoundError`，脚本里先 `Path.mkdir(parents=True, exist_ok=True)`。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，项目内 `.venv` 装 NumPy 2.5.5 与 matplotlib 3.11.2，三段脚本退出码均为 0，`model_line.png` 正常生成并目检过。验证完 `.venv` 已删除，按上面的安装步骤重建即可。
- 未验证：macOS / Linux 实跑；Python 3.11 + NumPy 2.4.x 组合实跑。
