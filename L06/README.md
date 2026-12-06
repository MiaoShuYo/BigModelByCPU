# L06 教学代码｜损失函数：模型如何判断错误

本目录是第 06 课的四段示例代码与数据文件，配合 `course/L06/lecture.md` 使用。这一课把第 05 课留下的八条误差变成一个数，先看带符号误差相加为什么靠不住，再平方求平均得到均方误差，用它给四组参数排名，最后固定 b 扫一遍 w，看损失呈碗状。**本课只评估、不调整参数**，每个 w 都是手动喂进去算的，程序没有在找。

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
projects/L06/
├── .venv/                 # 本地虚拟环境，不用提交
├── data/
│   └── house_prices.csv
├── output/
│   └── loss_curve.png     # step4 生成的图
├── step1_cancellation.py
├── step2_mse.py
├── step3_compare_params.py
├── step4_loss_curve.py
└── README.md
```

## 运行方法

四段脚本各自独立，依次运行：

```powershell
.venv\Scripts\python.exe step1_cancellation.py
.venv\Scripts\python.exe step2_mse.py
.venv\Scripts\python.exe step3_compare_params.py
.venv\Scripts\python.exe step4_loss_curve.py
```

`step4_loss_curve.py` 会把图画到 `output/loss_curve.png`，脚本自己建 `output/` 目录，从其它目录运行也能存对地方。

## 数据文件

`data/house_prices.csv` 与第 02、03、05 课同一批 8 套虚构房子，两列：`area`（面积，平米）、`price`（成交价，万元）。第一行是表头，文件以 UTF-8 保存。

## 预期输出

本机用 NumPy 2.5.5 + matplotlib 3.11.2 跑出的完整输出如下。

`step1_cancellation.py`：

```text
w = 2.5，b = 35.0（第 05 课最贴的一组）
  误差：+0.5  -3.0  -4.0  -7.0  -7.5  -3.5  +3.0  -10.0
  带符号和：-31.50
  绝对值之和：38.50

w = 2.0，b = 20.0（整批低估）
  误差：-42.0  -48.0  -55.0  -66.0  -70.0  -71.0  -76.0  -95.0
  带符号和：-523.00
  绝对值之和：523.00

w = 3.2，b = 0.0（整批高估）
  误差：+4.0  +4.0  +11.4  +19.6  +24.0  +35.0  +57.6  +53.0
  带符号和：+208.60
  绝对值之和：208.60

w = 2.92，b = 0.0（每平米均价当斜率，b 取 0）
  误差：-11.4  -12.8  -8.8  -5.0  -2.6  +5.6  +21.8  +13.8
  带符号和：+0.56
  绝对值之和：81.76
```

`step2_mse.py`：

```text
误差 shape：(8, 1)，dtype：float64
误差平方 shape：(8, 1)
循环实现：31.4688
向量化实现：31.4688
两种写法四位小数一致：31.4688 == 31.4688
```

`step3_compare_params.py`：

```text
参数组                带符号和     MSE
w=2.50, b= 35.0     -31.50    31.4688  第 05 课最贴的一组
w=2.00, b= 20.0    -523.00  4523.8750  整批低估
w=3.20, b=  0.0    +208.60  1059.2350  整批高估
w=2.92, b=  0.0      +0.56   137.2496  每平米均价当斜率，b 取 0

按 MSE 从小到大排名：
  第 1 名：w = 2.5，b = 35.0，MSE = 31.4688（第 05 课最贴的一组）
  第 2 名：w = 2.92，b = 0.0，MSE = 137.2496（每平米均价当斜率，b 取 0）
  第 3 名：w = 3.2，b = 0.0，MSE = 1059.2350（整批高估）
  第 4 名：w = 2.0，b = 20.0，MSE = 4523.8750（整批低估）
```

`step4_loss_curve.py`：

```text
w = 1.5   MSE = 10267.9688
w = 1.6   MSE = 8393.9650
w = 1.7   MSE = 6708.9288
w = 1.8   MSE = 5212.8600
w = 1.9   MSE = 3905.7588
w = 2.0   MSE = 2787.6250
w = 2.1   MSE = 1858.4587
w = 2.2   MSE = 1118.2600
w = 2.3   MSE = 567.0288
w = 2.4   MSE = 204.7650
w = 2.5   MSE = 31.4688
w = 2.6   MSE = 47.1400
w = 2.7   MSE = 251.7788
w = 2.8   MSE = 645.3850
w = 2.9   MSE = 1227.9588
w = 3.0   MSE = 1999.5000
w = 3.1   MSE = 2960.0088
w = 3.2   MSE = 4109.4850
w = 3.3   MSE = 5447.9287
w = 3.4   MSE = 6975.3400
w = 3.5   MSE = 8691.7188

这 21 格里最低的一格：w = 2.5，MSE = 31.4688
0.1 的步长只能定位到格子，真谷可能落在两格之间。
把 2.4 到 2.6 切细到 0.001：w ≈ 2.542，MSE = 15.0344
图已经保存到 D:\Project\大模型悬链CPU\projects\L06\output\loss_curve.png
```

路径里的目录会随你的放法不同，关键是最后生成了 `loss_curve.png`。

## 关于那张图

`output/loss_curve.png` 画的是固定 `b = 35` 时，21 个 w 各自对应的 MSE。横轴是 w，纵轴是 MSE（单位是万元的平方），曲线先降后升，呈碗状，最低一格标了 `lowest at w = 2.5`。21 个点来自 `np.linspace(1.5, 3.5, 21)`，两端都取到，2.5 是精确值。图内所有文字都是英文，因为 matplotlib 默认字体不含中文。脚本里 `matplotlib.use("Agg")` 写在 `import matplotlib.pyplot` 之前，图只用 `fig.savefig(...)` 保存，不用 `show()`。

## 几个容易踩的坑

- 带符号误差和接近零，不等于模型准。2.92/0 的八条误差最大到二十一万多，加起来却只剩 +0.56，平方求平均是 137.2496。
- `err * err` 是逐元素乘，形状仍是 `(8,1)`。用 `@` 是矩阵乘，不是 MSE 的写法。
- 除以套数 n，不是 n−1。这里不是样本方差，8 套房就是全部 8 条误差。
- MSE 的单位是万元的平方，只用来比参数好坏，不能读成“平均差多少万元”。
- 扫描网格用 `np.linspace(1.5, 3.5, 21)`，不要用 `np.arange(1.5, 3.6, 0.1)`。后者的第 11 个值实际是 2.500000000000001，算出来会打印 31.4687，和参数表的 31.4688 差在第四位。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，`.venv` 装 NumPy 2.5.5 与 matplotlib 3.11.2，四段脚本退出码均为 0，四组误差和与 MSE 与任务书锚表逐字一致，`loss_curve.png` 正常生成并目检。
- 未验证：macOS / Linux 实跑，以及 Python 3.11 + NumPy 2.4.x 组合实跑。
