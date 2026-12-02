"""step2_shape.py｜第 03 课第二步：形状，以及逐元素运算。

运行方式（在本目录下，用装了 numpy 的解释器）：
    .venv\\Scripts\\python.exe step2_shape.py
"""

import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致
np.set_printoptions(precision=2)

# 同一个 8 个数，三种装法，形状不一样
one_d = np.array([55, 60, 72, 88, 95, 105, 128, 140])
column = np.array([[55], [60], [72], [88], [95], [105], [128], [140]])
row = np.array([[55, 60, 72, 88, 95, 105, 128, 140]])

print(f"一维数组 shape：{one_d.shape}，ndim：{one_d.ndim}")
print(f"竖着放 shape：{column.shape}，ndim：{column.ndim}")
print(f"横着放 shape：{row.shape}，ndim：{row.ndim}")

# 逐元素运算：两个数组形状完全一致，对应位置各算各的
areas = np.array([[55], [60], [72], [88], [95], [105], [128], [140]], dtype=float)
prices = np.array([[172], [188], [219], [262], [280], [301], [352], [395]], dtype=float)

unit_price = prices / areas
print(f"两个数组的形状：{areas.shape} 和 {prices.shape}")
print(f"每平米单价：\n{unit_price}")
print(f"结果的形状：{unit_price.shape}")

# 标量：一个数组和一个数算，每个元素都跟这个数算
print(f"每套加 10 万：\n{prices + 10}")

# 列表上不能这么写：列表加 10 会直接报错，这里只用数组演算
print(f"数组和标量相乘：\n{prices * 2}")
