"""step3_gradcheck.py｜第 11 课第三步：拿数值梯度校验反推的梯度。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_gradcheck.py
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

dy = 2.0 * (y - t) / n
dW2 = h.T @ dy
db2 = dy.sum(axis=0)
dh = dy @ W2.T
dz1 = dh * (z1 > 0) + 0.0
dW1 = x.T @ dz1
db1 = dz1.sum(axis=0) + 0.0

params = {"W1": W1, "b1": b1, "W2": W2, "b2": b2}
grads = {"W1": dW1, "b1": db1, "W2": dW2, "b2": db2}


def loss_value(p):
    h_v = relu(x @ p["W1"] + p["b1"])
    y_v = h_v @ p["W2"] + p["b2"]
    return float(np.mean((y_v - t) ** 2))


def numeric_gradient(name, index, eps=1e-5):
    plus = {k: v.copy() for k, v in params.items()}
    minus = {k: v.copy() for k, v in params.items()}
    plus[name][index] += eps
    minus[name][index] -= eps
    return (loss_value(plus) - loss_value(minus)) / (2.0 * eps)


checks = [
    ("W1[0,0]", "W1", (0, 0)),
    ("b1[0]", "b1", (0,)),
    ("W1[5,3]", "W1", (5, 3)),
    ("b1[3]", "b1", (3,)),
    ("W2[5,0]", "W2", (5, 0)),
    ("W2[1,0]", "W2", (1, 0)),
]

print("参数          数值梯度        解析梯度         绝对差")
for label, name, index in checks:
    num = numeric_gradient(name, index)
    ana = float(grads[name][index])
    print(f"{label:<10} {num:15.10f} {ana:15.10f} {abs(num - ana):12.2e}")

print()
all_close = all(
    abs(numeric_gradient(name, index) - float(grads[name][index])) <= 1e-10
    for _, name, index in checks
)
print("本课通过线：六个参数的绝对差都不超过 1e-10（课程自定）")
print("全部通过：", all_close)
