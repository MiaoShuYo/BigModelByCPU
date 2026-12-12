"""step2_train_loop.py｜第 08 课第二步：完整训练循环，判停第一次登场。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_train_loop.py
"""

import csv
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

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


def mse_for(areas, prices, w, b):
    """给定一组 (w, b)，算这批房子的均方误差。"""
    err = areas * w + b - prices
    return float(np.mean(err * err))


def train(areas, prices, w, b, lr, tol, checkpoint=False, cap=500000):
    """完整循环：更新 → 重算损失 → 计数 → 比较。返回停止步数与最终参数。"""
    steps = 0
    mse = mse_for(areas, prices, w, b)
    prev = mse
    marks = {1, 2, 5, 10, 20, 50, 100}
    next_mark = 128
    while steps < cap:
        err = areas * w + b - prices
        gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘
        gb = 2 * np.mean(err)
        w = w - lr * gw
        b = b - lr * gb
        mse = mse_for(areas, prices, w, b)
        steps += 1
        if checkpoint and steps in marks:
            print(f"第 {steps} 步：MSE = {mse:.2f}")
        elif checkpoint and steps == next_mark:
            print(f"第 {steps} 步：MSE = {mse:.2f}")
            next_mark *= 2
        if abs(prev - mse) < tol:
            break
        prev = mse
    return steps, w, b, mse


areas, prices = load_house_data(DATA)
rng = np.random.default_rng(0)
w0, b0 = (float(x) for x in rng.normal(0, 1, size=2))
lr = 0.0001
tol = 1e-6

print(f"起点：w0 = {w0:.6f}，b0 = {b0:.6f}，MSE0 = {mse_for(areas, prices, w0, b0):.4f}")
print()
steps, w, b, mse = train(areas, prices, w0, b0, lr, tol, checkpoint=True)
print()
print(f"停在第 {steps} 步：w = {w:.6f}，b = {b:.6f}，MSE = {mse:.6f}")
print()

# 判太早的反例：把阈值放宽到 1e-3
steps_loose, w_loose, b_loose, mse_loose = train(areas, prices, w0, b0, lr, 1e-3)
print(f"判停放宽到 1e-3：第 {steps_loose} 步就停了，MSE = {mse_loose:.6f}，其实还没到底")
