"""step3_plot_line.py｜第 05 课第三步：把 8 个点和模型直线画在一起。

运行方式（在装了 numpy、matplotlib 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_plot_line.py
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


areas, prices = load_house_data(DATA)

# 画的是 w = 2.5、b = 35 这条线，直线用两个点确定
w, b = 2.5, 35.0
xline = np.array([50.0, 145.0])
yline = w * xline + b

fig, ax = plt.subplots(figsize=(6, 4))
ax.scatter(areas, prices, s=40, alpha=0.85, label="house sales")
ax.plot(xline, yline, color="tab:red", label="y = 2.5x + 35")
ax.set_xlabel("area (square meters)")
ax.set_ylabel("price (10k yuan)")
ax.set_title("House prices and the model line")
ax.legend()
ax.grid(True, alpha=0.3)

# 图存到脚本同目录的 output/ 下，目录不存在就先建好
out = Path(__file__).with_name("output")
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "model_line.png", dpi=120)

print("模型线：y = 2.5x + 35")
print(f"图已经保存到 {out / 'model_line.png'}")
