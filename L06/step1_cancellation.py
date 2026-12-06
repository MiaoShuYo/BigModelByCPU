"""step1_cancellation.py｜第 06 课第一步：带符号误差相加，为什么靠不住。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_cancellation.py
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

for w_value, b_value, note in GROUPS:
    w = np.array([[w_value]])
    err = predict(areas, w, b_value) - prices
    signed_sum = err.sum()
    abs_sum = np.abs(err).sum()
    print(f"w = {w_value}，b = {b_value}（{note}）")
    print("  误差：" + "  ".join(f"{e:+.1f}" for e in err.ravel()))
    print(f"  带符号和：{signed_sum:+.2f}")
    print(f"  绝对值之和：{abs_sum:.2f}")
    print()
