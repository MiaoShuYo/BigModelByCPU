"""step4_loss_curve.py｜第 06 课第四步：固定 b，扫一遍 w，画出损失曲线。

运行方式（在装了 numpy、matplotlib 的虚拟环境里）：
    .venv\\Scripts\\python.exe step4_loss_curve.py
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
b_fixed = 35.0

# 21 个等距的 w，从 1.5 到 3.5（含两端）
ws = np.linspace(1.5, 3.5, 21)
mses = np.array([mse_for(areas, prices, w_value, b_fixed) for w_value in ws])

for w_value, mse in zip(ws, mses):
    print(f"w = {w_value:.1f}   MSE = {mse:.4f}")

idx = int(np.argmin(mses))
print()
print(f"这 21 格里最低的一格：w = {ws[idx]:.1f}，MSE = {mses[idx]:.4f}")
print("0.1 的步长只能定位到格子，真谷可能落在两格之间。")

# 把 2.4 到 2.6 切细，看看谷底到底在哪
fine_ws = np.linspace(2.4, 2.6, 201)
fine_mses = np.array([mse_for(areas, prices, w_value, b_fixed) for w_value in fine_ws])
fine_idx = int(np.argmin(fine_mses))
print(f"把 2.4 到 2.6 切细到 0.001：w ≈ {fine_ws[fine_idx]:.3f}，MSE = {fine_mses[fine_idx]:.4f}")

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(ws, mses, marker="o", color="tab:blue", label="MSE(w)")
ax.annotate(
    f"lowest at w = {ws[idx]:.1f}",
    xy=(ws[idx], mses[idx]),
    xytext=(2.75, 60),
    arrowprops={"arrowstyle": "->"},
)
ax.set_xlabel("w (b = 35 fixed)")
ax.set_ylabel("MSE (10k CNY)^2")
ax.set_title("MSE for 21 values of w")
ax.grid(True, alpha=0.3)
ax.legend()

out = Path(__file__).with_name("output")
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "loss_curve.png", dpi=120)
print(f"图已经保存到 {out / 'loss_curve.png'}")
