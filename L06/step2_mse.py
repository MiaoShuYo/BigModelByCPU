"""step2_mse.py｜第 06 课第二步：用两种写法算同一个均方误差。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_mse.py
"""

import csv
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致
np.set_printoptions(precision=1)

DATA = Path(__file__).with_name("data") / "house_prices.csv"


def load_house_data(path):
    """读 CSV，返回两个 (8,1) 数组：面积、价格。"""
    areas = []
    prices = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)  # 跳过表头 area,price
        for row in reader:
            areas.append([float(row[0])])
            prices.append([float(row[1])])
    return np.array(areas), np.array(prices)


def predict(areas, w, b):
    """模型：预测 = 面积 @ w + b。"""
    return areas @ w + b


areas, prices = load_house_data(DATA)

w = np.array([[2.5]])
b = 35.0
err = predict(areas, w, b) - prices
print(f"误差 shape：{err.shape}，dtype：{err.dtype}")

# `*` 是逐元素乘（第 03 课），误差矩阵自己乘自己，形状仍是 (8,1)
squared = err * err
print(f"误差平方 shape：{squared.shape}")

total = 0.0
for i in range(len(err)):
    e = err[i, 0]
    total += e * e
loop_mse = total / len(err)

vec_mse = np.mean(err * err)

print(f"循环实现：{loop_mse:.4f}")
print(f"向量化实现：{vec_mse:.4f}")
print(f"两种写法四位小数一致：{loop_mse:.4f} == {vec_mse:.4f}")
