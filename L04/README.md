# L04 教学代码｜导数、梯度与计算图

本目录是第 04 课的四段示例代码，配合 `course/L04/lecture.md` 使用。这一课第二次装第三方包，除了 NumPy 还要装 matplotlib 来画图。

## 环境要求

- Python 3.11 及以上（本目录在 Python 3.13.3 上实测）。
- 依赖：标准库 + NumPy + matplotlib。
- 不需要 GPU、不需要联网运行。

## 安装

在本目录下建虚拟环境并装包：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install numpy matplotlib
python -c "import matplotlib; print(matplotlib.__version__)"
```

macOS / Linux 把激活命令换成 `source .venv/bin/activate`，`python` 换成 `python3`。最后一行会打印你装到的 matplotlib 版本，各自机器可能不同。

## 目录结构

```text
projects/L04/
├── .venv/                 # 本地虚拟环境，不用提交
├── output/
│   └── tangent.png        # step2 生成的图
├── step1_rate.py
├── step2_tangent.py
├── step3_partials.py
├── step4_graph.py
└── README.md
```

## 运行方法

四段脚本各自独立，依次运行：

```powershell
.venv\Scripts\python.exe step1_rate.py
.venv\Scripts\python.exe step2_tangent.py
.venv\Scripts\python.exe step3_partials.py
.venv\Scripts\python.exe step4_graph.py
```

`step2_tangent.py` 会把图画到 `output/tangent.png`，脚本自己建 `output/` 目录，从其它目录运行也能存对地方。

## 预期输出

本机用 NumPy 2.5.5 + matplotlib 3.11.2 跑出的完整输出如下。

`step1_rate.py`：

```text
从 x = 1 挪到 2，两点连线的斜率：3.0000

h 越来越小，斜率越来越接近一个数：
h = 1        斜率 = 3.0000  2 + h = 3.0000
h = 0.1      斜率 = 2.1000  2 + h = 2.1000
h = 0.01     斜率 = 2.0100  2 + h = 2.0100
h = 0.001    斜率 = 2.0010  2 + h = 2.0010
h = 0.0001   斜率 = 2.0001  2 + h = 2.0001

h = 1e-15 时，斜率 = 2.2204
```

`step2_tangent.py`：

```text
切线方程：y = 2x - 1，过点 (1, 1)
图已经保存到 D:\Project\大模型悬链CPU\projects\L04\output\tangent.png
```

路径里的目录会随你的放法不同，关键是最后生成了 `tangent.png`。

`step3_partials.py`：

```text
面积 100 平米，w = 2.5，b = 35，标签 298
预测 = 285 万，误差 = -13 万

∂e/∂w 数值差分：100.0000   精确值：100.0
∂e/∂b 数值差分：1.0000   精确值：1.0

梯度就是这两个偏导排成一排：(100, 1)
两个分量都是正的，说明 w 或 b 往大调，都会把误差往大推。
现在误差是 -13，估低了，正好需要往大推一点，让它靠近 0。
每次推多少、推几轮，是第 07 课的事。
```

`step4_graph.py`：

```text
按依赖顺序，一个一个节点地算：
  面积 × w    = 100 × 2.5 = 250
  乘积 + b    = 250 + 35 = 285
  预测 − 标签 = 285 − 298 = -13

把这三个值和第 01 课对一对，看是不是同一套数。
```

## 关于那张图

`output/tangent.png` 画的是 `y = x^2` 和它在 x=1 处的切线 `y = 2x - 1`，切点 (1,1) 用圆点标出。图里所有文字都是英文（`x`、`y`、`y = x^2`、`tangent y = 2x - 1`），因为 matplotlib 默认字体不含中文，写中文要另外配字体，本课先把这一层绕开。

脚本里 `matplotlib.use("Agg")` 写在 `import matplotlib.pyplot` 之前，后端要在创建任何图之前定好。图只用 `fig.savefig(...)` 保存，不用 `show()`，这样没有显示器的环境也能跑。

## 三个容易踩的坑

- 脚本里写 `plt.show()`：没有显示器的环境不会弹窗，只会给一条警告，本课统一用 `savefig`。
- `savefig` 存到不存在的目录：会抛 `FileNotFoundError`，脚本里用 `Path.mkdir(parents=True, exist_ok=True)` 先建目录。
- 图里写中文：默认字体会缺字，显示成方框或乱码，本课图内只用英文。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，项目内 `.venv` 装 NumPy 2.5.5 与 matplotlib 3.11.2，四段脚本退出码均为 0，`tangent.png` 正常生成并目检过。验证完 `.venv` 已删除，按上面的安装步骤重建即可。
- 未验证：macOS / Linux 实跑；Python 3.11 + NumPy 2.4.x 组合实跑。
