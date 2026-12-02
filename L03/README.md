# L03 教学代码｜NumPy 与矩阵运算

本目录是第 03 课的四段示例代码与数据文件，配合 `course/L03/lecture.md` 使用。这一课开始用第三方包，代码要在一个装过 NumPy 的虚拟环境里运行。

## 环境要求

- Python 3.12 及以上。NumPy 2.5 起要求 Python ≥3.12，3.11 上 `pip install numpy` 会自动装到 2.4.x，本目录的代码同样能跑。
- 只用到标准库和 NumPy，不需要 GPU、不需要联网运行，也不需要其它包。

## 第一次安装

在本目录下建虚拟环境并安装：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install numpy
python -c "import numpy; print(numpy.__version__)"
```

macOS / Linux 把激活命令换成 `source .venv/bin/activate`，`python` 换成 `python3`。最后一行会打印你装到的版本号，每个人的版本可能不同，本课不要求固定版本。

装完可以顺便看一眼装到哪里了：

```powershell
python -m pip list
```

## 目录结构

```text
projects/L03/
├── data/
│   └── house_prices.csv
├── .venv/                 # 本地虚拟环境，不用提交
├── step1_arrays.py
├── step2_shape.py
├── step3_hand_matmul.py
├── step4_numpy_matmul.py
└── README.md
```

## 运行方法

四段脚本各自独立，依次运行：

```powershell
.venv\Scripts\python.exe step1_arrays.py
.venv\Scripts\python.exe step2_shape.py
.venv\Scripts\python.exe step3_hand_matmul.py
.venv\Scripts\python.exe step4_numpy_matmul.py
```

`step3_hand_matmul.py` 只用标准库，不装 NumPy 也能用 `python step3_hand_matmul.py` 运行，方便和后面的 `@` 对拍。`step4_numpy_matmul.py` 按脚本自己的位置找数据文件，从其它目录运行也能读到。

## 数据文件

`data/house_prices.csv` 与第 02 课同一批 8 套虚构房子，两列：`area`（面积，平米）、`price`（成交价，万元）。第一行是表头，文件以 UTF-8 保存。

## 预期输出

本机用 NumPy 2.5.5 跑出的完整输出如下。数组里的空格、换行、小数位数都和真实输出一致。

`step1_arrays.py`：

```text
areas 的样子：[ 55  60  72  88  95 105 128 140]
areas 的 shape：(8,)，ndim：1，dtype：int64
areas_col 的样子：
[[ 55]
 [ 60]
 [ 72]
 [ 88]
 [ 95]
 [105]
 [128]
 [140]]
areas_col 的 shape：(8, 1)，ndim：2
数组整体乘 2：[110 120 144 176 190 210 256 280]
列表乘 2：[55, 60, 72, 88, 95, 105, 128, 140, 55, 60, 72, 88, 95, 105, 128, 140]
全整数的 dtype：int64
混入小数的 dtype：float64
prices[0] 的值是 172，类型是 <class 'numpy.int64'>
```

`step2_shape.py`：

```text
一维数组 shape：(8,)，ndim：1
竖着放 shape：(8, 1)，ndim：2
横着放 shape：(1, 8)，ndim：2
两个数组的形状：(8, 1) 和 (8, 1)
每平米单价：
[[3.13]
 [3.13]
 [3.04]
 [2.98]
 [2.95]
 [2.87]
 [2.75]
 [2.82]]
结果的形状：(8, 1)
每套加 10 万：
[[182.]
 [198.]
 [229.]
 [272.]
 [290.]
 [311.]
 [362.]
 [405.]]
数组和标量相乘：
[[344.]
 [376.]
 [438.]
 [524.]
 [560.]
 [602.]
 [704.]
 [790.]]
```

`step3_hand_matmul.py`：

```text
第一行第一列：1*5 + 2*7 = 19
第一行第二列：1*6 + 2*8 = 22
第二行第一列：3*5 + 4*7 = 43
第二行第二列：3*6 + 4*8 = 50
循环版结果：[[19, 22], [43, 50]]
```

`step4_numpy_matmul.py`：

```text
A @ B：
[[19 22]
 [43 50]]
形状：(2, 2) @ (2, 2) → (2, 2)
A * B（逐元素乘）：
[[ 5 12]
 [21 32]]
D @ E：
[[14]
 [32]]
形状：(2, 3) @ (3, 1) → (2, 1)
areas 的 shape：(8, 1)，prices 的 shape：(8, 1)
8 个单价：
[[3.13]
 [3.13]
 [3.04]
 [2.98]
 [2.95]
 [2.87]
 [2.75]
 [2.82]]
areas @ w + b：
[[172.5]
 [185. ]
 [215. ]
 [255. ]
 [272.5]
 [297.5]
 [355. ]
 [385. ]]
形状：(8, 1) @ (1, 1) → (8, 1)
第 05 课要训练的，就是这行式子里 X @ w + b 的 w 和 b。
```

## 两个容易踩的坑

- `@` 才是矩阵乘，`*` 是逐元素乘。`[[1,2],[3,4]]` 与 `[[5,6],[7,8]]` 用 `*` 得到 `[[5,12],[21,32]]`，不是矩阵乘的结果。
- 逐元素运算要求两个数组形状完全一致。`(8,)` 和 `(8,1)` 混着算不会报错，会悄悄扩成 `(8,8)`，本课示例统一把面积和价格都做成 `(8,1)`。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，在项目内临时建 `.venv` 装 NumPy 2.5.5 后跑通，四段脚本退出码均为 0；换回系统中的 NumPy 2.2.6 运行，输出与讲义逐行一致；从 `C:\` 运行 `step4_numpy_matmul.py` 正常。验证完 `.venv` 已删除，按上面的安装步骤重建即可。
- 未验证：macOS / Linux 实跑；Python 3.11 + NumPy 2.4.x 实跑。
