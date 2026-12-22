"""step2_neuron.py｜第 12 课第二步：一个神经元与 ReLU 负区。

运行方式：
    python step2_neuron.py
"""

import sys

from value_core import Value

sys.stdout.reconfigure(encoding="utf-8")

x1 = Value(2.0)
x2 = Value(0.0)
w1 = Value(-3.0)
w2 = Value(1.0)
b = Value(6.8813735870195432)
n = x1 * w1 + x2 * w2 + b
o = n.relu()
o.backward()

print("场景 B：一个神经元")
print("n.data：", repr(n.data))
print("o.data：", repr(o.data))
print("w1.grad：", repr(w1.grad))
print("w2.grad：", repr(w2.grad))
print("x1.grad：", repr(x1.grad))
print("x2.grad：", repr(x2.grad))
print("b.grad：", repr(b.grad))
print()

n2 = Value(-1.5)
o2 = n2.relu()
o2.backward()

print("场景 C：ReLU 负区")
print("o2.data：", repr(o2.data))
print("n2.grad：", repr(n2.grad))
