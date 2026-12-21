"""step4_forward_loop.py｜第 10 课第四步：用 for 循环重算前向传播。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step4_forward_loop.py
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

y = relu(x @ W1 + b1) @ W2 + b2

y_loop = np.zeros((200, 1))
for i in range(200):
    hidden = [0.0] * 16
    for j in range(16):
        total = 0.0
        for k in range(10):
            total += float(x[i, k]) * float(W1[k, j])
        z = total + float(b1[j])
        hidden[j] = z if z > 0.0 else 0.0
    total_out = 0.0
    for j in range(16):
        total_out += hidden[j] * float(W2[j, 0])
    y_loop[i, 0] = total_out + float(b2[0])

print(f"循环版 y[0]：{y_loop[0, 0]:.8f}，矩阵版 y[0]：{y[0, 0]:.8f}")
print("np.array_equal 判等：", np.array_equal(y_loop, y))
print("np.allclose 判等：", np.allclose(y_loop, y))
print("最大差：", repr(float(np.max(np.abs(y_loop - y)))))
print("矩阵乘并不神秘，它就是把这两个循环一次做完。")
