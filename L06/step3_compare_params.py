"""step3_compare_params.py｜第 06 课第三步：用 MSE 给第 05 课的四组参数排名次。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_compare_params.py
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

GROUPS = [
    (2.5, 35.0, "第 05 课最贴的一组"),
    (2.0, 20.0, "整批低估"),
    (3.2, 0.0, "整批高估"),
    (2.92, 0.0, "每平米均价当斜率，b 取 0"),
]

rows = []
for w_value, b_value, note in GROUPS:
    w = np.array([[w_value]])
    err = predict(areas, w, b_value) - prices
    rows.append((np.mean(err * err), w_value, b_value, note))

print("参数组                带符号和     MSE")
for mse, w_value, b_value, note in rows:
    w = np.array([[w_value]])
    signed_sum = (predict(areas, w, b_value) - prices).sum()
    print(f"w={w_value:4.2f}, b={b_value:5.1f}  {signed_sum:+9.2f}  {mse:9.4f}  {note}")

rows.sort()
print()
print("按 MSE 从小到大排名：")
for rank, (mse, w_value, b_value, note) in enumerate(rows, start=1):
    print(f"  第 {rank} 名：w = {w_value}，b = {b_value}，MSE = {mse:.4f}（{note}）")
