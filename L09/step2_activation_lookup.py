"""step2_activation_lookup.py｜第 09 课第二步：三种激活的数值速查表。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step2_activation_lookup.py
"""

import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def relu(z):
    """负数封 0，正数原样。"""
    return np.maximum(0, z)


def sigmoid(z):
    """把任何数压到 0 到 1 之间。"""
    return 1.0 / (1.0 + np.exp(-z))


inputs = [-3, -1, 0, 0.5, 2.5, 4]

print("输入        ReLU      sigmoid        tanh")
for x in inputs:
    print(f"{x:5g}  {relu(x):10.6f}  {sigmoid(x):12.6f}  {np.tanh(x):10.6f}")

print()
print(f"sigmoid(0) = {sigmoid(0):.6f}")
print(f"sigmoid(+2.540130) = {sigmoid(2.540130):.6f}，sigmoid(-2.540130) = {sigmoid(-2.540130):.6f}")
