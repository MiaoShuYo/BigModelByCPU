"""step1_linear_layers.py｜第 09 课第一步：两层线性折叠回一层。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_linear_layers.py
"""

import csv
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

DATA = Path(__file__).with_name("data") / "house_prices.csv"

W1 = 2.540130  # 项目①训练好的直线
B1 = 35.160451
W2 = 0.9  # 第二段线性：先乘 0.9，再加 1
B2 = 1.0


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


areas, _ = load_house_data(DATA)
z1 = W1 * areas + B1
stacked = W2 * z1 + B2

folded_w = W2 * W1
folded_b = W2 * B1 + B2
folded = folded_w * areas + folded_b
diff = np.abs(stacked - folded)

print("双层线性：先算 w1*x + b1，再套一层 0.9*z + 1")
print(f"折叠单层：w = 0.9 * {W1:.6f} = {folded_w:.6f}，b = 0.9 * {B1:.6f} + 1 = {folded_b:.6f}")
print()
print("面积      原直线 z1     过第二层      折叠单层       绝对差")
for area, a, b, c, d in zip(areas.ravel(), z1.ravel(), stacked.ravel(), folded.ravel(), diff.ravel()):
    print(f"{area:5.0f}  {a:12.6f}  {b:12.6f}  {c:12.6f}  {d:10.3e}")
print()
print(f"最大绝对差：{diff.max():.6e}")
print(f"82 平方米：z1 = {W1 * 82 + B1:.6f}，过第二层 = {(W2 * (W1 * 82 + B1) + B2):.6f}，"
      f"折叠单层 = {(folded_w * 82 + folded_b):.6f}")
