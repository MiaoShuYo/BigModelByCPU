"""step4_numpy_matmul.py｜第 03 课第四步：用 @ 验证手算，并回到房价。

运行方式（在本目录下，用装了 numpy 的解释器）：
    .venv\\Scripts\\python.exe step4_numpy_matmul.py
"""

import csv
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致
np.set_printoptions(precision=2)

# ---------- 第一部分：用手算过的 2×2 矩阵验证 @ ----------
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

C = A @ B
print(f"A @ B：\n{C}")
print(f"形状：{A.shape} @ {B.shape} → {C.shape}")

# 逐元素乘和矩阵乘是两回事，看第一格就知道
print(f"A * B（逐元素乘）：\n{A * B}")

# ---------- 第二部分：形状规则，再来一道 2×3 @ 3×1 ----------
D = np.array([[1, 2, 3], [4, 5, 6]])
E = np.array([[1], [2], [3]])
print(f"D @ E：\n{D @ E}")
print(f"形状：{D.shape} @ {E.shape} → {(D @ E).shape}")

# ---------- 第三部分：回到 8 套房子 ----------
DATA = Path(__file__).with_name("data") / "house_prices.csv"

areas_rows = []
prices_rows = []
with open(DATA, encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    next(reader)  # 跳过表头 area,price
    for line in reader:
        areas_rows.append([float(line[0])])
        prices_rows.append([float(line[1])])

areas = np.array(areas_rows)    # (8, 1)
prices = np.array(prices_rows)  # (8, 1)
print(f"areas 的 shape：{areas.shape}，prices 的 shape：{prices.shape}")

# 8 个单价一次算完：两个形状完全一致的数组逐元素相除
unit_price = prices / areas
print(f"8 个单价：\n{unit_price}")

# 矩阵乘预演：8×1 的特征矩阵，乘 1×1 的权重，再加一个偏置
w = np.array([[2.5]])
b = 35.0
predictions = areas @ w + b
print(f"areas @ w + b：\n{predictions}")
print(f"形状：{areas.shape} @ {w.shape} → {predictions.shape}")
print("第 05 课要训练的，就是这行式子里 X @ w + b 的 w 和 b。")
