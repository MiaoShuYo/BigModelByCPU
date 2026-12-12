"""step4_who_was_slow.py｜第 08 课第四步：w 先到位，b 拖长尾。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step4_who_was_slow.py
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
lr = 0.0001
tol = 1e-6

marks = [50, 250, 2000, 8000, 39042, 100000]
rows = []

steps = 0
w, b = w0, b0
mse = mse_for(areas, prices, w, b)
prev = mse
while steps < 500000:
    err = areas * w + b - prices
    gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘
    gb = 2 * np.mean(err)
    w = w - lr * gw
    b = b - lr * gb
    mse = mse_for(areas, prices, w, b)
    steps += 1
    if steps in marks:
        rows.append((steps, w, b, mse))
    if abs(prev - mse) < tol:
        break
    prev = mse

rows.append((steps, w, b, mse))
print("步数        w           b           MSE")
for step, w_value, b_value, mse_value in rows:
    print(f"{step:7d}  {w_value:10.6f}  {b_value:10.6f}  {mse_value:10.4f}")
print()
print(f"最终 MSE = {mse:.6f}")
print(f"b 自己走到 {b:.6f}，L07 手选的 35，差 {abs(b - 35):.6f}")
