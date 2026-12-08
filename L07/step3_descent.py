"""step3_descent.py｜第 07 课第三步：沿梯度的反方向，走五步。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_descent.py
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
w_value = 2.9
lr = 0.00005

err = predict(areas, np.array([[w_value]]), b) - prices
gw_start = 2 * np.mean(err * areas)
print(f"起点：w = {w_value:.4f}，gw = {gw_start:.4f}，MSE = {mse_for(areas, prices, w_value, b):.4f}")
print()
print("步      w             gw              MSE")
for k in range(5):
    err = predict(areas, np.array([[w_value]]), b) - prices
    gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘
    w_value = w_value - lr * gw
    mse = mse_for(areas, prices, w_value, b)
    print(f"{k + 1:2d}  {w_value:10.4f}  {gw:12.4f}  {mse:12.4f}")
