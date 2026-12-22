# L12 教学代码｜自动求导的核心原理

本目录是第 12 课的五段示例代码，配合 `course/L12/lecture.md` 使用。内核 `value_core.py` 定义一个极简的 `Value` 类，让加法和乘法顺手记下局部导数，再用拓扑排序从结果倒着走一遍。四段 step 脚本分别跑手工小账、一个神经元、两个样本共享参数，以及重入和拓扑排序两个坑。全部只用 Python 标准库，不 import numpy，不读 csv，不画图。

## 环境要求

- Python 3.12 及以上（本目录在 Python 3.13.3 上实测）。
- 不需要第三方库，不需要 GPU，不需要联网运行。

## 目录结构

```text
projects/L12/
├── value_core.py
├── step1_manual_chain.py
├── step2_neuron.py
├── step3_shared_param.py
├── step4_pitfalls.py
└── README.md
```

## 运行方法

五段脚本各自独立，在目录下依次运行：

```powershell
python value_core.py
python step1_manual_chain.py
python step2_neuron.py
python step3_shared_param.py
python step4_pitfalls.py
```

四段 step 脚本从同目录导入 `Value`，所以要在 `projects/L12` 目录下运行，或者从其他目录用绝对路径把它们当作脚本启动。每段都只算几个小对象，本机很快跑完。

## 预期输出

本机用 Python 3.13.3 跑出的完整输出如下。

`value_core.py`：

```text
L.data = -8.000000, a.grad = 6.000000
```

`step1_manual_chain.py`：

```text
节点    data       grad
e    -6.000000   -2.000000
d     4.000000   -2.000000
L    -8.000000    1.000000
c    10.000000   -2.000000
a     2.000000    6.000000
b    -3.000000   -4.000000
f    -2.000000    4.000000

拓扑顺序： in(2.0) → in(-3.0) → *(-6.0) → in(10.0) → +(4.0) → in(-2.0) → *(-8.0)
```

`step2_neuron.py`：

```text
场景 B：一个神经元
n.data： 0.8813735870195432
o.data： 0.8813735870195432
w1.grad： 2.0
w2.grad： 0.0
x1.grad： -3.0
x2.grad： 1.0
b.grad： 1.0

场景 C：ReLU 负区
o2.data： 0.0
n2.grad： 0.0
```

`step3_shared_param.py`：

```text
loss.data： 5.125
w.grad： -6.5
中心差分 w.grad： -6.5000000000203775
两者差值： 2.04e-11
```

`step4_pitfalls.py`：

```text
坑 1：同一个 a 被用两次
用 +=：a.grad = 2.0
用 =：a.grad = 1.0

坑 2：共享的非叶中间节点 u，被 p 和 q 两个分支用到
去重后 a.grad = 16.0 （z = 6a + 10a = 16a，应为 16.0）
去重后拓扑顺序： in(1.0) → in(2.0) → *(2.0) → in(3.0) → *(6.0) → in(5.0) → *(10.0) → +(16.0)

错误顺序（先 p、q 后 u）a.grad = 0.0
正确顺序 a.grad = 16.0

逐节点手推顺序（z→p→q→u）：u.grad = 8.0

对照：叶子节点不受顺序影响
x.grad = 4.0 （x 是叶子，无论什么顺序都是 4.0）
```

## 内核在做什么

`Value` 有五个属性，其中三样是核心：`data` 装数值，`grad` 装梯度，`_children` 记住它是从谁算出来的。`__add__` 和 `__mul__` 每次都返回一个新的 `Value`，并在内部定义一个 `_backward` 闭包，把局部导数和上游梯度乘起来，累加到子节点的 `grad`。

`build_topo` 先把一个节点的所有 `_children` 递归处理完，再把这个节点加进列表，所以每个节点都在它的使用者之前出现。`backward` 从结果节点开始，先把结果的 `grad` 设为 `1.0`，再按拓扑顺序的反方向依次调用每个节点的 `_backward`。

`__add__`/`__mul__` 在 `other` 不是 `Value` 时用 `Value(other)` 包一层，所以 `x * 3`、`w + 1` 这样的写法可以直接用。

## 几个容易踩的坑

- 反向传播里必须用 `self.grad += ...`，不能写成 `self.grad = ...`。同一个 `a` 被用两次时，`+=` 得 2.0，`=` 只得 1.0，而且不会报错。
- 拓扑顺序不能省。共享的非叶中间节点 `u` 被 `p` 和 `q` 同时使用时，要先把两个分支的梯度汇总完，再轮到 `u`。本演示先 `p`、`q` 后 `u` 的错序会得到 `a.grad=0.0`，其他不排序的写法会得到别的错误值，只有按拓扑顺序才是正确的 16.0。叶子 `x` 被 `y` 和 `z` 同时用到时结果都是 4.0，看不出顺序问题。
- `backward` 从结果的 `grad = 1.0` 开始，不是从 0 开始。根节点先设为 1.0，后面的节点才能靠累加把梯度传下去。
- `set()` 判重用的是对象身份，`Value` 没有重写 `__eq__`/`__hash__`，所以同一个对象只进一次、长得很像的两个不同对象各算各的。默认按身份不等于是说 `hash(v)` 的数值等于 `id(v)`。
- `__slots__` 是本课的省内存和防手滑写法，不是正确性必需，去掉它五个锚值仍然算得对。
- `__add__`/`__mul__` 返回新对象，前向的每个中间节点和各自的 `grad` 才留得住。这是课程推理，Python 文档只规定运算返回结果。
- 没有定义 `__iadd__` 时，`loss += d * d` 会回退成 `loss = loss.__add__(d * d)`，也就是绑定到新对象。本课统一写成 `loss = loss + d * d`，让“每次加法造一个新节点”看得见。
- 本课不 import numpy，也不读任何数据文件，所有数值都是代码里直接写的小例子。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，五段脚本退出码均为 0，全部输出与讲义逐字一致，锚值逐位对上。
- 未验证：macOS / Linux 实跑，以及 Python 3.11 及更早版本的实跑。
