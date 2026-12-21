"""step3_collapse_compare.py｜第 10 课第三步：有激活与无激活的两条路。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_collapse_compare.py
"""

import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def relu(z):
    """负数封 0，非负数原样。"""
    return np.maximum(0, z)


rng = np.random.default_rng(0)
x = rng.uniform(0.0, 1.0, size=(200, 10))
W1 = rng.uniform(-1.0, 1.0, size=(10, 16))
b1 = rng.uniform(-1.0, 1.0, size=16)
W2 = rng.uniform(-1.0, 1.0, size=(16, 1))
b2 = rng.uniform(-1.0, 1.0, size=1)

h = relu(x @ W1 + b1)
y = h @ W2 + b2

Wc = W1 @ W2
bc = b1 @ W2 + b2
y_lin = x @ Wc + bc

print("带 ReLU 的第 1 个样本输出：", f"{y[0, 0]:.6f}")
print("去掉激活、折叠成一层后的第 1 个样本输出：", f"{y_lin[0, 0]:.6f}")
print("200 个样本两种做法的最大差：", f"{np.max(np.abs(y - y_lin)):.6f}")
print("批量输出 y[:8]：")
print(" / ".join(f"{v:.8f}" for v in y[:8, 0]))
print("全量 y.sum()：", f"{float(np.sum(y)):.8f}")
print("Wc 的形状：", Wc.shape, "，Wc.sum()：", f"{float(np.sum(Wc)):.6f}")
print("bc 的形状：", bc.shape, "，bc：", f"{float(bc[0]):.6f}")
print()

row_alive = np.mean(h > 0, axis=1)
zero_rows = int(np.sum(np.all(h == 0, axis=1)))
print(f"200×16 个隐单元的平均活比例：{float(np.mean(h > 0)):.6f}")
print(f"最稀的一行活比例：{float(np.min(row_alive)):.6f}")
print(f"最密的一行活比例：{float(np.max(row_alive)):.6f}")
print(f"全零行：{zero_rows} 行")
