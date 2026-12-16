"""step4_activation_shapes.py｜第 09 课第四步：把三种激活画在一张图里。

运行方式（在装了 numpy 和 matplotlib 的虚拟环境里）：
    .venv\\Scripts\\python.exe step4_activation_shapes.py
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # 不弹窗，直接存图
import matplotlib.pyplot as plt
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

OUT = Path(__file__).with_name("output") / "activation_shapes.png"


def relu(z):
    return np.maximum(0, z)


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


x = np.linspace(-5, 5, 401)

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(x, relu(x), label="ReLU", color="tab:blue", linestyle="-")
ax.plot(x, sigmoid(x), label="sigmoid", color="tab:orange", linestyle="--")
ax.plot(x, np.tanh(x), label="tanh", color="tab:green", linestyle="-.")
ax.axhline(0, color="gray", linewidth=0.8)
ax.axvline(0, color="gray", linewidth=0.8)
ax.set_xlabel("z")
ax.set_ylabel("activation(z)")
ax.set_title("Three activation functions")
ax.legend()
ax.grid(alpha=0.3)
fig.tight_layout()

OUT.parent.mkdir(exist_ok=True)
fig.savefig(OUT, dpi=150)
plt.close(fig)

print(f"ReLU(-5 / 0 / 5) = {relu(-5):.6f} / {relu(0):.6f} / {relu(5):.6f}")
print(f"sigmoid(-5 / 0 / 5) = {sigmoid(-5):.6f} / {sigmoid(0):.6f} / {sigmoid(5):.6f}")
print(f"tanh(-5 / 0 / 5) = {np.tanh(-5):.6f} / {np.tanh(0):.6f} / {np.tanh(5):.6f}")
print(f"图已经保存到 {OUT}")
