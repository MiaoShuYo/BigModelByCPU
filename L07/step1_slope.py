"""step1_slope.py｜第 07 课第一步：站在一格上，看损失往哪边陡。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_slope.py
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


def mse_for(areas, prices, w_value, b_value):
    """给定一组 (w, b)，算这批房子的均方误差。"""
    w = np.array([[w_value]])
    err = predict(areas, w, b_value) - prices
    return np.mean(err * err)


areas, prices = load_house_data(DATA)
b = 35.0

mse24 = mse_for(areas, prices, 2.4, b)
mse25 = mse_for(areas, prices, 2.5, b)
mse26 = mse_for(areas, prices, 2.6, b)
print(f"w = 2.4 的 MSE：{mse24:.4f}")
print(f"w = 2.5 的 MSE：{mse25:.4f}")
print(f"w = 2.6 的 MSE：{mse26:.4f}")
print()

# 用 2.4 和 2.6 两格估一个斜率，间隔是 0.2
numeric = (mse26 - mse24) / 0.2

# 同一个点位，用平方展开后的公式直接算
w = np.array([[2.5]])
err = predict(areas, w, b) - prices
gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘

print(f"数值斜率 (MSE(2.6) - MSE(2.4)) / 0.2：{numeric:.4f}")
print(f"公式梯度 2 * mean(err * area)：{gw:.4f}")
print(f"打印四位小数一致：{numeric:.4f} == {gw:.4f}")
print(f"两者差的尾数：{numeric - gw:.2e}")
