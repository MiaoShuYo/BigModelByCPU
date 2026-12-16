"""step3_relu_bend.py｜第 09 课第三步：给直线加一个 ReLU，让拐点出现。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_relu_bend.py
"""

import csv
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

DATA = Path(__file__).with_name("data") / "house_prices.csv"

W = 2.540130  # 项目①训练好的直线
B = 35.160451
THRESHOLD = 300.0  # 演示用的门槛，不是训练出来的参数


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


def relu(z):
    """负数封 0，正数原样。"""
    return np.maximum(0, z)


areas, _ = load_house_data(DATA)
z = W * areas + B
straight = relu(z)
shifted = relu(z - THRESHOLD)

print(f"面积      原直线值     ReLU 直套    relu(z - {THRESHOLD:.0f})")
for area, a, b, c in zip(areas.ravel(), z.ravel(), straight.ravel(), shifted.ravel()):
    print(f"{area:5.0f}  {a:11.2f}  {b:12.2f}  {c:14.2f}")
print()
print(f"直套 ReLU 与原直线的最大差：{np.abs(straight - z).max():.6e}")
zero_count = int(np.sum(shifted == 0))
positive = areas.ravel()[shifted.ravel() > 0]
zeros = areas.ravel()[shifted.ravel() == 0]
print(f"relu(z - {THRESHOLD:.0f}) 被压成 0 的点：{zero_count} 个", end="")
if zero_count == 0:
    print("，拐点在数据范围左侧，8 个点都原样放行")
elif positive.size == 0:
    print("，8 个点全为 0，看不到往上的那半截")
else:
    print(f"，拐点落在 {zeros.max():.0f} 与 {positive.min():.0f} 平方米之间")
print()
print(f"82 平方米：原直线 {W * 82 + B:.6f}，ReLU 后 {relu(W * 82 + B):.6f}，"
      f"再套 0.9*z + 1 得 {0.9 * relu(W * 82 + B) + 1:.6f}")
