# L07 教学代码｜梯度下降：模型如何自动改进

本目录是第 07 课的四段示例代码与数据文件，配合 `course/L07/lecture.md` 使用。这一课接着第 06 课的损失碗，回答机器怎么站在一个 w 上判断往哪挪：先用两格损失差分出斜率，再用公式直接算梯度，然后沿反方向走五步，最后换四个学习率看三种命运。只走五步、只动 w，完整的循环留给第 08 课。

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

macOS / Linux 把激活命令换成 `source .venv/bin/activate`，`python` 换成 `python3`。

## 目录结构

```text
projects/L07/
├── .venv/                 # 本地虚拟环境，不用提交
├── data/
│   └── house_prices.csv
├── output/
│   └── lr_compare.png     # step4 生成的图
├── step1_slope.py
├── step2_gradient.py
├── step3_descent.py
├── step4_lr_compare.py
└── README.md
```

## 运行方法

四段脚本各自独立，依次运行：

```powershell
.venv\Scripts\python.exe step1_slope.py
.venv\Scripts\python.exe step2_gradient.py
.venv\Scripts\python.exe step3_descent.py
.venv\Scripts\python.exe step4_lr_compare.py
```

`step4_lr_compare.py` 会把图画到 `output/lr_compare.png`，脚本自己建 `output/` 目录。

## 数据文件

`data/house_prices.csv` 与第 02 至 06 课同一批 8 套虚构房子，两列：`area`（面积，平米）、`price`（成交价，万元）。第一行是表头，文件以 UTF-8 保存。

## 预期输出

本机用 NumPy 2.5.5 + matplotlib 3.11.2 跑出的完整输出如下。

`step1_slope.py`：

```text
w = 2.4 的 MSE：204.7650
w = 2.5 的 MSE：31.4688
w = 2.6 的 MSE：47.1400

数值斜率 (MSE(2.6) - MSE(2.4)) / 0.2：-788.1250
公式梯度 2 * mean(err * area)：-788.1250
打印四位小数一致：-788.1250 == -788.1250
两者差的尾数：-2.27e-13
```

`step2_gradient.py`：

```text
w      b           gw         gb        MSE  说明
2.9000   35.0    6770.5750    66.4250  1227.9587  碗的右坡
2.4000   35.0   -2677.8000   -26.4500   204.7650  碗的左坡
2.5000   35.0    -788.1250    -7.8750    31.4688  碗底附近
2.9200    0.0     647.2600     0.1400   137.2496  第 06 课的 2.92/0

gb(2.5, 35) = 2 × (−31.50) / 8 = -7.8750
gb(2.92, 0) = 2 × (+0.56) / 8 = +0.1400
```

`step3_descent.py`：

```text
起点：w = 2.9000，gw = 6770.5750，MSE = 1227.9587

步      w             gw              MSE
 1      2.5615     6770.5750       18.7244
 2      2.5428      373.4818       15.0449
 3      2.5418       20.6022       15.0337
 4      2.5417        1.1365       15.0336
 5      2.5417        0.0627       15.0336
```

`step4_lr_compare.py`：

```text
lr = 0.00005（起点 w = 2.9000）
  第 1 步：w = 2.5615，gw = 6770.5750，MSE = 18.7244
  第 2 步：w = 2.5428，gw = 373.4818，MSE = 15.0449
  第 3 步：w = 2.5418，gw = 20.6022，MSE = 15.0337
  第 4 步：w = 2.5417，gw = 1.1365，MSE = 15.0336
  第 5 步：w = 2.5417，gw = 0.0627，MSE = 15.0336

lr = 0.0001（起点 w = 2.9000）
  第 1 步：w = 2.2229，gw = 6770.5750，MSE = 975.0901
  第 2 步：w = 2.8253，gw = -6023.6113，MSE = 774.9390
  第 3 步：w = 2.2894，gw = 5359.0564，MSE = 616.5152
  第 4 步：w = 2.7662，gw = -4767.8185，MSE = 491.1193
  第 5 步：w = 2.3420，gw = 4241.8089，MSE = 391.8657

lr = 0.0002（起点 w = 2.9000）
  第 1 步：w = 1.5459，gw = 6770.5750，MSE = 9384.6212
  第 2 步：w = 5.3094，gw = -18817.7976，MSE = 72393.0964
  第 3 步：w = -5.1508，gw = 52301.2458，MSE = 559120.1103
  第 4 步：w = 23.9219，gw = -145363.4676，MSE = 4318982.3384
  第 5 步：w = -56.8813，gw = 404015.9537，MSE = 33363115.0289

lr = 0.001（起点 w = 2.9000）
  第 1 步：w = -3.8706，gw = 6770.5750，MSE = 388507.2629
  第 2 步：w = 117.3007，gw = -121171.2881，MSE = 124431613.2506
  第 3 步：w = -2051.2715，gw = 2168572.2509，MSE = 39854652097.5870
  第 4 步：w = 36759.1239，gw = -38810395.4306，MSE = 12765192405980.9102
  第 5 步：w = -657820.8205，gw = 694579944.4232，MSE = 4088610203491453.0000

图已经保存到 D:\Project\大模型悬链CPU\projects\L07\output\lr_compare.png
```

路径里的目录会随你的放法不同，关键是最后生成了 `lr_compare.png`。

## 关于那张图

`output/lr_compare.png` 是固定 `b = 35` 的损失碗，上面叠了四个学习率各走五步的轨迹。横轴是 w，纵轴是 MSE。坐标轴故意钉在 x 从 1.4 到 3.6、y 从 0 到 5000，这样进碗底的蓝线看得清，发散的绿线和红线正好用出框表示跑出去了。图例文字全部写死成 `lr = 0.00005` 这类字面量，不用 f-string 塞浮点，免得打成 `5e-05`。图内所有文字都是英文，因为 matplotlib 默认字体不含中文。脚本里 `matplotlib.use("Agg")` 写在 `import matplotlib.pyplot` 之前。

## 几个容易踩的坑

- 梯度是负的，w 要往大调。公式里那个减号就是干这个的，别把这个符号看反。
- 学习率 0.00005 不要写成 5e-05，讲义和代码统一十进制写法。
- 起点 w = 2.9、b = 35 的 MSE 是 1227.9587。上一课扫描表 2.9 那格是 1227.9588，差在末位，来源是网格生成，两个数不要并排印。
- 四条轨迹直接叠画会被发散轨迹拉爆坐标轴，必须固定 `xlim` 和 `ylim`。
- 图例用字面量，别用 f-string 拼浮点。
- 只有 w 在走，b 固定 35，这是教学演示，不是完整训练。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，NumPy 2.5.5 与 matplotlib 3.11.2，四段脚本退出码均为 0，锚表逐位一致，`lr_compare.png` 正常生成并目检。
- 未验证：macOS / Linux 实跑，以及 Python 3.11 + NumPy 2.4.x 组合实跑。
