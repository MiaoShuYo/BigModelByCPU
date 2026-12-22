"""step1_manual_chain.py｜第 12 课第一步：场景 A 的手工小账。

运行方式：
    python step1_manual_chain.py
"""

import sys

from value_core import Value, build_topo

sys.stdout.reconfigure(encoding="utf-8")

a = Value(2.0)
b = Value(-3.0)
c = Value(10.0)
e = a * b
d = e + c
f = Value(-2.0)
L = d * f
L.backward()

nodes = [("e", e), ("d", d), ("L", L), ("c", c), ("a", a), ("b", b), ("f", f)]

print("节点    data       grad")
for name, node in nodes:
    print(f"{name:<4} {node.data:9.6f} {node.grad:11.6f}")

print()
topo = build_topo(L)
parts = []
for node in topo:
    if node._op == "":
        parts.append(f"in({node.data:.1f})")
    else:
        parts.append(f"{node._op}({node.data:.1f})")
print("拓扑顺序：", " → ".join(parts))
