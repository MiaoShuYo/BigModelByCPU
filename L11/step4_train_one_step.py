"""step4_train_one_step.py｜第 11 课第四步：拿真实梯度走一步，再走 1000 步。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step4_train_one_step.py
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


def loss_of(W1v, b1v, W2v, b2v):
    h = relu(x @ W1v + b1v)
    y = h @ W2v + b2v
    return float(np.mean((y - t) ** 2))


def train(steps, lr):
    W1c = W1.copy()
    b1c = b1.copy()
    W2c = W2.copy()
    b2c = b2.copy()
    out = {}
    for step in range(1, steps + 1):
        z1 = x @ W1c + b1c
        h = relu(z1)
        y = h @ W2c + b2c
        dy = 2.0 * (y - t) / 200
        dW2 = h.T @ dy
        db2 = dy.sum(axis=0)
        dh = dy @ W2c.T
        dz1 = dh * (z1 > 0) + 0.0
        dW1 = x.T @ dz1
        db1 = dz1.sum(axis=0)
        W1c -= lr * dW1
        b1c -= lr * db1
        W2c -= lr * dW2
        b2c -= lr * db2
        if step in (1, 100, 500, 1000):
            out[step] = loss_of(W1c, b1c, W2c, b2c)
    return out


start_loss = loss_of(W1, b1, W2, b2)
history = train(1000, 0.05)

print("起点 loss：", repr(start_loss))
print("lr = 0.05")
print("第 1 步：", repr(history[1]))
print("一步下降：", repr(start_loss - history[1]))
print("第 100 步：", repr(history[100]))
print("第 500 步：", repr(history[500]))
print("第 1000 步：", repr(history[1000]))
