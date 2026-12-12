# L08 教学代码｜手写完整训练循环

本目录是第 08 课的四段示例代码与数据文件，配合 `course/L08/lecture.md` 使用。这一课把第 07 课的一步连成完整循环：用固定种子造随机起点，同时更新 w 和 b，相邻损失变化小于 1e-6 就停，再把过程画成双对数的 Loss 曲线。跑完停在第 237413 步，落在 15.015335。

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
projects/L08/
├── .venv/                 # 本地虚拟环境，不用提交
├── data/
│   └── house_prices.csv
├── output/
│   └── loss_curve.png     # step3 生成的图
├── step1_random_start.py
├── step2_train_loop.py
├── step3_loss_curve.py
├── step4_who_was_slow.py
└── README.md
```

## 运行方法

四段脚本各自独立，依次运行：

```powershell
.venv\Scripts\python.exe step1_random_start.py
.venv\Scripts\python.exe step2_train_loop.py
.venv\Scripts\python.exe step3_loss_curve.py
.venv\Scripts\python.exe step4_who_was_slow.py
```

`step3_loss_curve.py` 会把图画到 `output/loss_curve.png`，脚本自己建 `output/` 目录。step2 和 step3 各跑一遍二十多万步的循环，本机 CPU 每段几秒到十几秒，慢机器按倍数估。

## 数据文件

`data/house_prices.csv` 与第 02 至 07 课同一批 8 套虚构房子，两列：`area`（面积，平米）、`price`（成交价，万元）。第一行是表头，文件以 UTF-8 保存。

## 预期输出

本机用 NumPy 2.5.5 + matplotlib 3.11.2 跑出的完整输出如下。

`step1_random_start.py`：

```text
seed = 0，随机起点：w0 = 0.125730，b0 = -0.132105
起点 MSE：72169.5757

同 seed 重跑：w0 = 0.125730，b0 = -0.132105
两次结果相同：True

seed = 1：w0 = 0.345584，b0 = 0.821618
```

`step2_train_loop.py`：

```text
起点：w0 = 0.125730，b0 = -0.132105，MSE0 = 72169.5757

第 1 步：MSE = 57173.62
第 2 步：MSE = 45299.13
第 5 步：MSE = 22555.05
第 10 步：MSE = 7109.11
第 20 步：MSE = 803.46
第 50 步：MSE = 127.24
第 100 步：MSE = 126.43
第 128 步：MSE = 126.32
第 256 步：MSE = 125.83
第 512 步：MSE = 124.84
第 1024 步：MSE = 122.90
第 2048 步：MSE = 119.12
第 4096 步：MSE = 111.95
第 8192 步：MSE = 99.06
第 16384 步：MSE = 78.20
第 32768 步：MSE = 50.71
第 65536 步：MSE = 26.40
第 131072 步：MSE = 16.15

停在第 237413 步：w = 2.540130，b = 35.160451，MSE = 15.015335

判停放宽到 1e-3：第 39042 步就停了，MSE = 43.702842，其实还没到底
```

`step3_loss_curve.py`：

```text
起点 MSE：72169.5757
停在第 237413 步：w = 2.540130，b = 35.160451，MSE = 15.015335
记录点数：2380
图已经保存到 D:\Project\大模型悬链CPU\projects\L08\output\loss_curve.png
```

`step4_who_was_slow.py`：

```text
步数        w           b           MSE
     50    2.878402   -0.073857    127.2401
    250    2.885252    0.050700    125.8492
   2000    2.874726    1.121581    119.2951
   8000    2.840975    4.555055     99.6276
  39042    2.713006   17.573526     43.7028
 100000    2.596251   29.451191     18.4242
 237413    2.540130   35.160451     15.0153

最终 MSE = 15.015335
b 自己走到 35.160451，L07 手选的 35，差 0.160451
```

## 关于那张图

`output/loss_curve.png` 是步数与损失的曲线，横轴纵轴都取对数。前段第 1、2、5、10、20、50、100 步密采，之后每 100 步记一个点，一共 2380 个点。停止点用 `annotate` 标出，文字坐标用 `textcoords="axes fraction"`，初始损失 72169.5757 写进标注文字，x = 0 不上对数轴。图内所有文字都是英文，因为 matplotlib 默认字体不含中文。脚本里 `matplotlib.use("Agg")` 写在 `import matplotlib.pyplot` 之前。

## 几个容易踩的坑

- seed 不固定，起点每次都变。用 `np.random.default_rng(0)`，别用系统时间。
- seed 的可复现只限同一台机器、同一个 NumPy 版本，换版本可能变。
- 步数口径是更新、重算损失、比较、计数，比较写在更新前会差一步。
- 判停阈值太松会提前停，1e-3 会停在 39042 步、MSE 43.702842。
- 图只画线性轴会看到一根竖线，必须双对数加前段密采。
- 15.0153 与上一课的 15.0336 不是一回事，后者是 b 固定 35 的一维碗底。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，NumPy 2.5.5 与 matplotlib 3.11.2，四段脚本退出码均为 0，终点与锚值逐位一致，`loss_curve.png` 正常生成并目检。
- 未验证：macOS / Linux 实跑，以及 Python 3.11 + NumPy 2.4.x 组合实跑。
