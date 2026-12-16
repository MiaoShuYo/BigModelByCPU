"""run_training.py｜入口脚本：装配训练、写参数文件、画损失曲线。"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # 后端要定在任何图创建之前

import matplotlib.pyplot as plt
import numpy as np

from trainer import gradients, load_house_data, mse, train

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "house_prices.csv"
PARAMS = BASE / "model_params.txt"


def make_curve(areas, prices, w0, b0, lr, tol):
    """按第 08 课的采样口径再跑一遍，返回步数与损失两个列表。"""
    marks = {1, 2, 5, 10, 20, 50, 100}
    rec_steps = []
    rec_mse = []
    w = w0
    b = b0
    steps = 0
    prev = mse(areas, prices, w, b)
    while steps < 500000:
        gw, gb = gradients(areas, prices, w, b)
        w = w - lr * gw
        b = b - lr * gb
        cur = mse(areas, prices, w, b)
        steps += 1
        if steps in marks or steps % 100 == 0:
            rec_steps.append(steps)
            rec_mse.append(cur)
        if abs(prev - cur) < tol:
            break
        prev = cur
    return rec_steps, rec_mse


areas, prices = load_house_data(DATA)

rng = np.random.default_rng(0)
w0, b0 = (float(x) for x in rng.normal(0, 1, size=2))
lr = 0.0001
tol = 1e-6

print(f"起点：w0 = {w0:.6f}，b0 = {b0:.6f}，MSE0 = {mse(areas, prices, w0, b0):.4f}")

steps, w, b, final_mse = train(areas, prices, w0, b0, lr, tol)
print(f"停在第 {steps} 步：w = {w:.6f}，b = {b:.6f}，MSE = {final_mse:.6f}")

PARAMS.write_text(f"w = {w:.6f}\nb = {b:.6f}\n", encoding="utf-8")
print(f"参数已写入 {PARAMS.name}")

rec_steps, rec_mse = make_curve(areas, prices, w0, b0, lr, tol)
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(rec_steps, rec_mse, marker=".", markersize=2, color="tab:blue")
ax.set_xscale("log")
ax.set_yscale("log")
ax.annotate(
    f"stop: step {steps}\nMSE {final_mse:.6f}\nstart MSE 72169.5757",
    xy=(steps, final_mse),
    xytext=(0.35, 0.55),
    textcoords="axes fraction",
    arrowprops={"arrowstyle": "->"},
)
ax.set_xlabel("step (log scale)")
ax.set_ylabel("MSE (log scale)")
ax.set_title("Training loss: fast drop then long tail")
ax.grid(True, alpha=0.3, which="both")

out = BASE / "output"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "loss_curve.png", dpi=120)
print(f"图已写入 {out / 'loss_curve.png'}")
