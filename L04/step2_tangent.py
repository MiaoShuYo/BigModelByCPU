"""step2_tangent.py｜第 04 课第二步：画出函数和它的一条切线。

运行方式（在装了 numpy、matplotlib 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_tangent.py
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # 后端要定在任何图创建之前

import matplotlib.pyplot as plt
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致


def f(x):
    return x * x


# 曲线：在 [-1, 3] 上取 200 个点，连起来就是 y = x^2
x = np.linspace(-1, 3, 200)
y = f(x)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, y, label="y = x^2")

# 切线 y = 2x - 1：两点确定一条直线，x=-1 时 y=-3，x=3 时 y=5
ax.plot([-1, 3], [-3, 5], label="tangent y = 2x - 1")

# 切点 (1, 1)
ax.plot([1], [1], "o")
ax.annotate("(1, 1)", xy=(1, 1), xytext=(1.35, 0.35))

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("y = x^2 and its tangent at x = 1")
ax.legend()
ax.grid(True, alpha=0.3)

# 图存到脚本同目录的 output/ 下，目录不存在就先建好
out = Path(__file__).with_name("output")
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "tangent.png", dpi=120)

print("切线方程：y = 2x - 1，过点 (1, 1)")
print(f"图已经保存到 {out / 'tangent.png'}")
