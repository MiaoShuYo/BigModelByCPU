"""step1_random_start.py｜第 08 课第一步：用固定种子造一个随机起点。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_random_start.py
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


areas, prices = load_house_data(DATA)

rng = np.random.default_rng(0)
w0, b0 = (float(x) for x in rng.normal(0, 1, size=2))
print(f"seed = 0，随机起点：w0 = {w0:.6f}，b0 = {b0:.6f}")
print(f"起点 MSE：{mse_for(areas, prices, w0, b0):.4f}")
print()

# 同一个 seed 再跑一遍，序列一模一样
rng2 = np.random.default_rng(0)
w0_again, b0_again = (float(x) for x in rng2.normal(0, 1, size=2))
print(f"同 seed 重跑：w0 = {w0_again:.6f}，b0 = {b0_again:.6f}")
print(f"两次结果相同：{w0 == w0_again and b0 == b0_again}")
print()

# 换一个 seed，数字就全变了
rng3 = np.random.default_rng(1)
w1, b1 = (float(x) for x in rng3.normal(0, 1, size=2))
print(f"seed = 1：w0 = {w1:.6f}，b0 = {b1:.6f}")
