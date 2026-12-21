"""step5_no_activation.py｜第 11 课第五步：去掉 ReLU 的反例。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step5_no_activation.py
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


def loss_of(W1v, b1v, W2v, b2v, use_relu):
    z1 = x @ W1v + b1v
    h = relu(z1) if use_relu else z1
    y = h @ W2v + b2v
    return float(np.mean((y - t) ** 2))


def train(steps, lr, use_relu):
    W1c = W1.copy()
    b1c = b1.copy()
    W2c = W2.copy()
    b2c = b2.copy()
    out = {}
    for step in range(1, steps + 1):
        z1 = x @ W1c + b1c
        h = relu(z1) if use_relu else z1
        y = h @ W2c + b2c
        dy = 2.0 * (y - t) / 200
        dW2 = h.T @ dy
        db2 = dy.sum(axis=0)
        dh = dy @ W2c.T
        dz1 = dh * (z1 > 0) + 0.0 if use_relu else dh
        dW1 = x.T @ dz1
        db1 = dz1.sum(axis=0)
        W1c -= lr * dW1
        b1c -= lr * db1
        W2c -= lr * dW2
        b2c -= lr * db2
        if step in (100, 500, 1000, 5000, 10000, 20000):
            out[step] = loss_of(W1c, b1c, W2c, b2c, use_relu)
    return out, W1c, b1c, W2c, b2c


start_no = loss_of(W1, b1, W2, b2, False)
no_hist, W1n, b1n, W2n, b2n = train(1000, 0.002, False)

Wc = W1n @ W2n
bc = b1n @ W2n + b2n
y_fold = x @ Wc + bc
loss_fold = float(np.mean((y_fold - t) ** 2))

long_hist, L1, Lb1, L2, Lb2 = train(20000, 0.002, False)
Lc = L1 @ L2
Lbc = Lb1 @ L2 + Lb2
loss_long_fold = float(np.mean((x @ Lc + Lbc - t) ** 2))

xb = np.hstack([x, np.ones((x.shape[0], 1))])
coef, *_ = np.linalg.lstsq(xb, t, rcond=None)
y_ls = xb @ coef
loss_ls = float(np.mean((y_ls - t) ** 2))

yes_hist, *_ = train(1000, 0.05, True)

print("无激活起点 loss：", repr(start_no))
print("去掉 ReLU，lr = 0.002")
print("第 100 步：", repr(no_hist[100]))
print("第 500 步：", repr(no_hist[500]))
print("第 1000 步：", repr(no_hist[1000]))
print("折叠成单层的 loss：", repr(loss_fold))
print("Wc.sum()：", repr(float(np.sum(Wc))))
print("bc：", repr(float(bc[0])))
print()
print("继续练同一组参数：")
print("第 5000 步：", repr(long_hist[5000]))
print("第 10000 步：", repr(long_hist[10000]))
print("第 20000 步：", repr(long_hist[20000]))
print("第 20000 步再折叠成单层：", repr(loss_long_fold))
print("线性模型的最小二乘下限：", repr(loss_ls))
print("第 20000 步与下限之差：", repr(long_hist[20000] - loss_ls))
print("有 ReLU，lr = 0.05，第 1000 步：", repr(yes_hist[1000]))
