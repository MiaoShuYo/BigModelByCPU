"""step1_arrays.py｜第 03 课第一步：把列表换成数组。

运行方式（在本目录下，用装了 numpy 的解释器）：
    .venv\\Scripts\\python.exe step1_arrays.py
"""

import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致
np.set_printoptions(precision=2)

# 第 02 课的两个列表，原样搬过来
areas_list = [55, 60, 72, 88, 95, 105, 128, 140]
prices_list = [172, 188, 219, 262, 280, 301, 352, 395]

# np.array 把列表变成数组，一维数组的元素排成一行
areas = np.array(areas_list)
prices = np.array(prices_list)

# 二维数组要多一层方括号，每个元素自己也是一行
areas_col = np.array([[55], [60], [72], [88], [95], [105], [128], [140]])

print(f"areas 的样子：{areas}")
print(f"areas 的 shape：{areas.shape}，ndim：{areas.ndim}，dtype：{areas.dtype}")

print(f"areas_col 的样子：\n{areas_col}")
print(f"areas_col 的 shape：{areas_col.shape}，ndim：{areas_col.ndim}")

# 整体运算：数组直接乘 2，每个元素都乘 2
print(f"数组整体乘 2：{areas * 2}")

# 同样的写法用在列表上不是“每个数乘 2”，而是把列表重复两遍
print(f"列表乘 2：{areas_list * 2}")

# dtype：全整数得到 int64，混入小数得到 float64
print(f"全整数的 dtype：{np.array([172, 188]).dtype}")
print(f"混入小数的 dtype：{np.array([172, 188.0]).dtype}")

# 取一个元素，类型名带 numpy 前缀
print(f"prices[0] 的值是 {prices[0]}，类型是 {type(prices[0])}")
