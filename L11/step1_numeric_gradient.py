"""step1_numeric_gradient.py｜第 11 课第一步：用中心差分量两个梯度。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_numeric_gradient.py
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


def loss_value(params):
    h = relu(x @ params["W1"] + params["b1"])
    y = h @ params["W2"] + params["b2"]
    return float(np.mean((y - t) ** 2))


params = {"W1": W1, "b1": b1, "W2": W2, "b2": b2}

h = relu(x @ W1 + b1)
y = h @ W2 + b2
start_loss = float(np.mean((y - t) ** 2))

print(f"y[0,0]：{y[0, 0]:.6f}")
print("起点 loss：", repr(start_loss))
print("t.sum()：", repr(float(np.sum(t))))
print("t[:5]：", " / ".join(f"{v:.6f}" for v in t[:5, 0]))
print("(y - t).sum()：", repr(float(np.sum(y - t))))
print()


def numeric_gradient(name, index, eps=1e-5):
    plus = {k: v.copy() for k, v in params.items()}
    minus = {k: v.copy() for k, v in params.items()}
    plus[name][index] += eps
    minus[name][index] -= eps
    return (loss_value(plus) - loss_value(minus)) / (2.0 * eps)


g_b2 = numeric_gradient("b2", (0,))
g_w2 = numeric_gradient("W2", (0, 0))

print(f"b2 的数值梯度：{float(g_b2):.8f}（完整值 {float(g_b2)!r}）")
print(f"W2[0,0] 的数值梯度：{float(g_w2):.8f}（完整值 {float(g_w2)!r}）")
print()

param_count = W1.size + b1.size + W2.size + b2.size
forward_count = param_count * 2
multiply_adds = 200 * 10 * 16 + 200 * 16 * 1
print(f"参数个数：{param_count}")
print(f"每个参数 2 次前向，共 {forward_count} 次前向")
print(f"一次前向乘加：200×10×16 + 200×16×1 = {multiply_adds}")
print(f"总乘加：{forward_count} × {multiply_adds} = {forward_count * multiply_adds}，约 1359 万次")
