"""step4_lr_compare.py｜第 07 课第四步：四个学习率，走五步，看命运。

运行方式（在装了 numpy、matplotlib 的虚拟环境里）：
    .venv\\Scripts\\python.exe step4_lr_compare.py
"""

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # 后端要定在任何图创建之前

import matplotlib.pyplot as plt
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
w_start = 2.9

LRS = [
    (0.00005, "lr = 0.00005"),
    (0.0001, "lr = 0.0001"),
    (0.0002, "lr = 0.0002"),
    (0.001, "lr = 0.001"),
]

fig, ax = plt.subplots(figsize=(6, 4))

ws = np.linspace(1.5, 3.5, 201)
bowl = np.array([mse_for(areas, prices, w_value, b) for w_value in ws])
ax.plot(ws, bowl, color="0.6", label="MSE(w)")

for lr, label in LRS:
    w_value = w_start
    traj_w = [w_value]
    traj_mse = [mse_for(areas, prices, w_value, b)]
    print(f"{label}（起点 w = {w_start:.4f}）")
    for k in range(5):
        err = predict(areas, np.array([[w_value]]), b) - prices
        gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘
        w_value = w_value - lr * gw
        mse = mse_for(areas, prices, w_value, b)
        traj_w.append(w_value)
        traj_mse.append(mse)
        print(f"  第 {k + 1} 步：w = {w_value:.4f}，gw = {gw:.4f}，MSE = {mse:.4f}")
    print()
    ax.plot(traj_w, traj_mse, marker="o", markersize=4, label=label)

ax.set_xlim(1.4, 3.6)
ax.set_ylim(0, 5000)
ax.set_xlabel("w (b = 35 fixed)")
ax.set_ylabel("MSE")
ax.set_title("MSE bowl and four learning-rate paths")
ax.grid(True, alpha=0.3)
ax.legend()

out = Path(__file__).with_name("output")
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "lr_compare.png", dpi=120)
print(f"图已经保存到 {out / 'lr_compare.png'}")
