"""step2_one_sample.py｜第 10 课第二步：手算第 1 个样本的 16 个隐单元。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_one_sample.py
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

print("x[0] 的 10 个特征：")
print(" / ".join(f"{v:.6f}" for v in x[0]))
print()

z = x[0] @ W1 + b1
a = relu(z)
products = np.zeros(16)

print("神经元        z      relu(z)         W2     relu*W2")
for j in range(16):
    w2_v = float(W2[j, 0])
    if a[j] > 0:
        products[j] = float(a[j]) * w2_v
    else:
        products[j] = 0.0
    print(f"{j:4d}  {z[j]:10.6f}  {a[j]:10.6f}  {w2_v:10.6f}  {products[j]:10.6f}")

print()
alive = int(np.sum(a > 0))
print(f"活神经元：{alive} 个，死神经元：{16 - alive} 个")

rounded_sum = sum(round(float(products[j]), 6) for j in range(16))
full_sum = float(np.sum(products))
print(f"按表内六位小数相加：{rounded_sum:.6f}")
print(f"全精度求和：{full_sum:.6f}（完整值 {full_sum!r}）")
print(f"加 b2 = {float(b2[0]):.6f}（完整值 {float(b2[0])!r}）")
print(f"输出：{full_sum + float(b2[0]):.6f}")

dot0 = float(x[0] @ W1[:, 0])
print(f"首神经元拆开：点乘 {dot0:.6f}，加偏置 {b1[0]:.6f}，得 z = {dot0 + float(b1[0]):.6f}")
