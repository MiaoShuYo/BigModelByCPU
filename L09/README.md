# L09 教学代码｜神经元与激活函数

本目录是第 09 课的四段示例代码与数据文件，配合 `course/L09/lecture.md` 使用。这一课从项目①训练好的直线出发，先看两层线性怎么折叠回一层，再给直线套上 ReLU、sigmoid、tanh 三种激活，最后用平移门槛的 ReLU 让拐点出现。四段都只做计算和画图，不训练参数。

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

macOS / Linux 请按 Python venv 教程里对应系统的写法激活，本项目仅在 Windows 实测，其他系统未验证。

## 目录结构

```text
projects/L09/
├── .venv/                 # 本地虚拟环境，不用提交
├── data/
│   └── house_prices.csv
├── output/
│   └── activation_shapes.png  # step4 生成的图
├── step1_linear_layers.py
├── step2_activation_lookup.py
├── step3_relu_bend.py
├── step4_activation_shapes.py
└── README.md
```

## 运行方法

四段脚本各自独立，依次运行：

```powershell
.venv\Scripts\python.exe step1_linear_layers.py
.venv\Scripts\python.exe step2_activation_lookup.py
.venv\Scripts\python.exe step3_relu_bend.py
.venv\Scripts\python.exe step4_activation_shapes.py
```

`step4_activation_shapes.py` 会把图画到 `output/activation_shapes.png`，脚本自己建 `output/` 目录。四段都只算几十个数，本机 CPU 一两秒内跑完，慢机器按倍数估。

## 数据文件

`data/house_prices.csv` 与第 02 至 08 课、项目①同一批 8 套虚构房子，两列：`area`（面积，平米）、`price`（成交价，万元）。第一行是表头，文件以 UTF-8 保存。本课的直线参数取自项目①训练终点，w = 2.540130，b = 35.160451。

## 预期输出

本机用 NumPy 2.5.5 + matplotlib 3.11.2 跑出的完整输出如下。

`step1_linear_layers.py`：

```text
双层线性：先算 w1*x + b1，再套一层 0.9*z + 1
折叠单层：w = 0.9 * 2.540130 = 2.286117，b = 0.9 * 35.160451 + 1 = 32.644406

面积      原直线 z1     过第二层      折叠单层       绝对差
   55    174.867601    158.380841    158.380841   0.000e+00
   60    187.568251    169.811426    169.811426   0.000e+00
   72    218.049811    197.244830    197.244830   0.000e+00
   88    258.691891    233.822702    233.822702   0.000e+00
   95    276.472801    249.825521    249.825521   0.000e+00
  105    301.874101    272.686691    272.686691   5.684e-14
  128    360.297091    325.267382    325.267382   5.684e-14
  140    390.778651    352.700786    352.700786   5.684e-14

最大绝对差：5.684342e-14
82 平方米：z1 = 243.451111，过第二层 = 220.106000，折叠单层 = 220.106000
```

`step2_activation_lookup.py`：

```text
输入        ReLU      sigmoid        tanh
   -3    0.000000      0.047426   -0.995055
   -1    0.000000      0.268941   -0.761594
    0    0.000000      0.500000    0.000000
  0.5    0.500000      0.622459    0.462117
  2.5    2.500000      0.924142    0.986614
    4    4.000000      0.982014    0.999329

sigmoid(0) = 0.500000
sigmoid(+2.540130) = 0.926908，sigmoid(-2.540130) = 0.073092
```

`step3_relu_bend.py`：

```text
面积      原直线值     ReLU 直套    relu(z - 300)
   55       174.87        174.87            0.00
   60       187.57        187.57            0.00
   72       218.05        218.05            0.00
   88       258.69        258.69            0.00
   95       276.47        276.47            0.00
  105       301.87        301.87            1.87
  128       360.30        360.30           60.30
  140       390.78        390.78           90.78

直套 ReLU 与原直线的最大差：0.000000e+00
relu(z - 300) 被压成 0 的点：5 个，拐点落在 95 与 105 平方米之间

82 平方米：原直线 243.451111，ReLU 后 243.451111，再套 0.9*z + 1 得 220.106000
```

`step4_activation_shapes.py`：

```text
ReLU(-5 / 0 / 5) = 0.000000 / 0.000000 / 5.000000
sigmoid(-5 / 0 / 5) = 0.006693 / 0.500000 / 0.993307
tanh(-5 / 0 / 5) = -0.999909 / 0.000000 / 0.999909
图已经保存到 D:\Project\大模型悬链CPU\projects\L09\output\activation_shapes.png
```

## 关于那张图

`output/activation_shapes.png` 把三条激活曲线画在同一张图里，横轴 z 从 −5 到 5，纵轴 activation(z)。ReLU 是蓝色实线，负半轴贴 0，过了 0 按 45 度上升。sigmoid 是橙色虚线，从 0 附近爬到 1 附近，过 (0, 0.5)。tanh 是绿色点划线，从 −1 附近爬到 1 附近，过原点。灰色细线标出 x = 0 和 y = 0。图内所有文字都是英文，因为 matplotlib 默认字体不含中文。脚本里 `matplotlib.use("Agg")` 写在 `import matplotlib.pyplot` 之前。

## 几个容易踩的坑

- `step1` 的折叠单层要把参数乘开：w 乘 0.9，b 乘 0.9 再加 1，忘了加 1 会对不上。
- 叠层差值是 5.684342e-14 的浮点零头，不是 0，也不是模型有第二层就多了本事。
- 直接给 8 个预测套 ReLU 看不到拐点，8 个数全是正的，ReLU 原样放行。要演示拐点得先平移，代码里用 `z - 300`。
- 门槛 300 是演示用的数，不是训练出来的参数，改它可以换拐点位置，表头和拐点那一行会跟着 `THRESHOLD` 自动更新。
- `tanh(10)` 打印六位会显示 1.000000，表里用 4 就是为了看到 0.999329 还没到顶。
- `sigmoid` 的输入不要一下给到上千，`np.exp` 会溢出报警，本课表内输入在 −3 到 4 之间，安全。
- 图里三条线要分清，颜色和线型都留了区别，只靠颜色在黑白打印下不行。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，NumPy 2.5.5 与 matplotlib 3.11.2，四段脚本退出码均为 0，全部输出与讲义逐字一致，`activation_shapes.png` 正常生成并目检。
- 未验证：macOS / Linux 实跑，以及 Python 3.11 + NumPy 2.4.x 组合实跑。
