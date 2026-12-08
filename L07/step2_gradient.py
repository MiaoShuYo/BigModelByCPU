"""step2_gradient.py｜第 07 课第二步：两行公式，把梯度算出来。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_gradient.py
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


def gradient_for(areas, prices, w_value, b_value):
    """给定一组 (w, b)，返回 (gw, gb, MSE)。"""
    w = np.array([[w_value]])
    err = predict(areas, w, b_value) - prices
    gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘
    gb = 2 * np.mean(err)
    mse = np.mean(err * err)
    return gw, gb, mse


areas, prices = load_house_data(DATA)

POINTS = [
    (2.9, 35.0, "碗的右坡"),
    (2.4, 35.0, "碗的左坡"),
    (2.5, 35.0, "碗底附近"),
    (2.92, 0.0, "第 06 课的 2.92/0"),
]

print(f"{'w':>6} {'b':>6} {'gw':>12} {'gb':>10} {'MSE':>10}  说明")
for w_value, b_value, note in POINTS:
    gw, gb, mse = gradient_for(areas, prices, w_value, b_value)
    print(f"{w_value:6.4f} {b_value:6.1f} {gw:12.4f} {gb:10.4f} {mse:10.4f}  {note}")

print()
print(f"gb(2.5, 35) = 2 × (−31.50) / 8 = {2 * (-31.50) / 8:+.4f}")
print(f"gb(2.92, 0) = 2 × (+0.56) / 8 = {2 * (0.56) / 8:+.4f}")
