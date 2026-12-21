"""step2_backprop_manual.py｜第 11 课第二步：手写四组梯度。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_backprop_manual.py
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
t = rng.uniform(0.0, 10.0, size=(200, 1))

n = 200
z1 = x @ W1 + b1
h = relu(z1)
y = h @ W2 + b2
loss = float(np.mean((y - t) ** 2))

dy = 2.0 * (y - t) / n
dW2 = h.T @ dy
db2 = dy.sum(axis=0)
dh = dy @ W2.T
dz1 = dh * (z1 > 0) + 0.0
dW1 = x.T @ dz1
db1 = dz1.sum(axis=0) + 0.0

print("起点 loss：", repr(loss))
print("dW2.sum()：", repr(float(np.sum(dW2))))
print("db2：", repr(float(db2[0])))
print("dW1.sum()：", repr(float(np.sum(dW1))))
print("db1.sum()：", repr(float(np.sum(db1))))
print()
print("dW2 的 16 个值：")
print(" / ".join(f"{v:.8f}" for v in dW2[:, 0]))
print("db1 的 16 个值：")
print(" / ".join(f"{v:.8f}" for v in db1))
print("dW1[0,:6]：")
print(" / ".join(f"{v:.8f}" for v in dW1[0, :6]))
print()
print("dy[0]：", repr(float(dy[0, 0])))
print("dh[0,:4]：", " / ".join(f"{v:.8f}" for v in dh[0, :4]))
print("dz1[0,:4]：", " / ".join(f"{v:.8f}" for v in dz1[0, :4]))
print(f"dz1 中为 0 的比例：{float(np.mean(z1 <= 0)):.5f}")
print()

dW2_zeros = [j for j in range(16) if float(dW2[j, 0]) == 0.0]
db1_zeros = [j for j in range(16) if float(db1[j]) == 0.0]
dead_cols = [j for j in range(16) if np.all(z1[:, j] <= 0)]
alive_samples = np.sum(z1 > 0, axis=0)

print("dW2 中恰为 0 的下标：", dW2_zeros)
print("db1 中恰为 0 的下标：", db1_zeros)
print("dW1 中恰为 0 的元素个数：", int(np.sum(dW1 == 0.0)))
print("全程关闭的隐单元：", dead_cols)
print("单元 15 活着的样本数：", int(alive_samples[15]))
