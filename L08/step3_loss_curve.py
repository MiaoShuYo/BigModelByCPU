"""step3_loss_curve.py｜第 08 课第三步：把损失随步数的变化画成曲线。

运行方式（在装了 numpy、matplotlib 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_loss_curve.py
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


def mse_for(areas, prices, w, b):
    """给定一组 (w, b)，算这批房子的均方误差。"""
    err = areas * w + b - prices
    return float(np.mean(err * err))


areas, prices = load_house_data(DATA)
rng = np.random.default_rng(0)
w0, b0 = (float(x) for x in rng.normal(0, 1, size=2))
lr = 0.0001
tol = 1e-6

# 前段密采，之后每 100 步记一次
marks = {1, 2, 5, 10, 20, 50, 100}
rec_steps = []
rec_mse = []

steps = 0
w, b = w0, b0
mse = mse_for(areas, prices, w, b)
mse0 = mse
prev = mse
while steps < 500000:
    err = areas * w + b - prices
    gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘
    gb = 2 * np.mean(err)
    w = w - lr * gw
    b = b - lr * gb
    mse = mse_for(areas, prices, w, b)
    steps += 1
    if steps in marks or steps % 100 == 0:
        rec_steps.append(steps)
        rec_mse.append(mse)
    if abs(prev - mse) < tol:
        break
    prev = mse

print(f"起点 MSE：{mse0:.4f}")
print(f"停在第 {steps} 步：w = {w:.6f}，b = {b:.6f}，MSE = {mse:.6f}")
print(f"记录点数：{len(rec_steps)}")

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(rec_steps, rec_mse, marker=".", markersize=2, color="tab:blue")
ax.set_xscale("log")
ax.set_yscale("log")
ax.annotate(
    f"stop: step {steps}\nMSE {mse:.6f}\nstart MSE {mse0:.4f}",
    xy=(steps, mse),
    xytext=(0.35, 0.55),
    textcoords="axes fraction",
    arrowprops={"arrowstyle": "->"},
)
ax.set_xlabel("step (log scale)")
ax.set_ylabel("MSE (log scale)")
ax.set_title("Training loss: fast drop then long tail")
ax.grid(True, alpha=0.3, which="both")

out = Path(__file__).with_name("output")
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "loss_curve.png", dpi=120)
print(f"图已经保存到 {out / 'loss_curve.png'}")
