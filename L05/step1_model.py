"""step1_model.py｜第 05 课第一步：把一个线性模型写成一个函数。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_model.py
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
print(f"面积 shape：{areas.shape}，价格 shape：{prices.shape}")

# w 必须是 (1,1) 的数组，b 是普通数字
w = np.array([[2.5]])
b = 35.0
y_hat = predict(areas, w, b)
print(f"w 的 shape：{w.shape}，预测的 shape：{y_hat.shape}")
print(f"8 个预测：\n{y_hat}")

# 手算对拍：55 平米那一套
print(f"手算第一套：2.5 × 55 + 35 = {2.5 * 55 + 35:.1f}")
print(f"数组第一行：{y_hat[0, 0]:.1f}")
