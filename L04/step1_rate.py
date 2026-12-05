"""step1_rate.py｜第 04 课第一步：两点连线，看变化率。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step1_rate.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致


def f(x):
    """本课一直用的函数：x 的平方。"""
    return x * x


def forward_rate(x, h):
    """从 x 挪 h 那么远，两点连线的斜率。"""
    return (f(x + h) - f(x)) / h


print(f"从 x = 1 挪到 2，两点连线的斜率：{forward_rate(1, 1):.4f}")
print()
print("h 越来越小，斜率越来越接近一个数：")
for h in [1, 0.1, 0.01, 0.001, 0.0001]:
    value = forward_rate(1, h)
    print(f"h = {h:<8g} 斜率 = {value:.4f}  2 + h = {2 + h:.4f}")
print()
print(f"h = 1e-15 时，斜率 = {forward_rate(1, 1e-15):.4f}")
