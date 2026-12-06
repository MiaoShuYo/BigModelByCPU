"""step2_manual_tune.py｜第 05 课第二步：人肉换几组参数，看整批预测怎么变。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_manual_tune.py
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


def show_one_group(areas, prices, w_value, b_value, note):
    """用一组 (w, b) 打印 8 个预测和逐条误差。"""
    w = np.array([[w_value]])
    y_hat = predict(areas, w, b_value)
    diff = y_hat - prices
    print(f"w = {w_value}，b = {b_value}（{note}）")
    for i in range(len(areas)):
        print(
            f"  面积 {areas[i, 0]:.0f} → 预测 {y_hat[i, 0]:.1f}，"
            f"实际 {prices[i, 0]:.0f}，误差 {diff[i, 0]:+.1f}"
        )
    print()


areas, prices = load_house_data(DATA)

show_one_group(areas, prices, 2.5, 35.0, "第 01 课手调出来的老朋友，三组里最贴")
show_one_group(areas, prices, 2.0, 20.0, "斜率偏小、截距也小，整体低估")
show_one_group(areas, prices, 3.2, 0.0, "斜率偏大，一路高估，大的那几套差得最远")

# 还有一个“有依据的起点”：2.92 是第 02 课算出来的每平米均价，b 取 0
show_one_group(areas, prices, 2.92, 0.0, "有依据的起点：第 02 课的每平米均价，b 取 0")
