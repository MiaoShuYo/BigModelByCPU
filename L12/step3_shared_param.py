"""step3_shared_param.py｜第 12 课第三步：两个样本共享一个 w。

运行方式：
    python step3_shared_param.py
"""

import sys

from value_core import Value

sys.stdout.reconfigure(encoding="utf-8")

w = Value(0.5)
loss = Value(0.0)
for xv, tv in zip([Value(1.0), Value(2.0)], [3.0, 3.0]):
    d = w * xv + Value(-tv)
    loss = loss + d * d
loss = loss * Value(0.5)
loss.backward()

print("loss.data：", repr(loss.data))
print("w.grad：", repr(w.grad))


def loss_for(w_value):
    total = 0.0
    for xv, tv in zip([1.0, 2.0], [3.0, 3.0]):
        d = w_value * xv - tv
        total += d * d
    return 0.5 * total


eps = 1e-5
numeric = (loss_for(0.5 + eps) - loss_for(0.5 - eps)) / (2.0 * eps)
print("中心差分 w.grad：", repr(numeric))
print("两者差值：", f"{abs(numeric - w.grad):.2e}")
