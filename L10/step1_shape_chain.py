"""step1_shape_chain.py｜第 10 课第一步：形状链与参数账。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_shape_chain.py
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

print("x 的形状：", x.shape)
print("x @ W1 的形状：", (x @ W1).shape)
print("x @ W1 + b1 的形状：", (x @ W1 + b1).shape)
print("relu(x @ W1 + b1) 的形状：", h.shape)
print("relu(...) @ W2 的形状：", (h @ W2).shape)
print("relu(...) @ W2 + b2、y 的形状：", y.shape)
print()

single = x[0:1]
h_single = relu(single @ W1 + b1)
y_single = h_single @ W2 + b2

print("单样本 x[0:1]：", single.shape)
print("x[0:1] @ W1：", (single @ W1).shape)
print("x[0:1] @ W1 + b1：", (single @ W1 + b1).shape)
print("relu(...)：", h_single.shape)
print("relu(...) @ W2：", (h_single @ W2).shape)
print("relu(...) @ W2 + b2、y：", y_single.shape)
print()

print("权重：10×16 + 16×1 =", 10 * 16 + 16 * 1)
print("偏置：16 + 1 =", 16 + 1)
print("合计：176 + 17 =", 10 * 16 + 16 * 1 + 16 + 1)
