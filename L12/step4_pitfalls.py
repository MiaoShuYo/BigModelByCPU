"""step4_pitfalls.py｜第 12 课第四步：重入与去重两个必修坑。

运行方式：
    python step4_pitfalls.py
"""

import sys

from value_core import Value, build_topo

sys.stdout.reconfigure(encoding="utf-8")


class AssignValue(Value):
    """只把 __add__ 的梯度累加改成赋值，用来复现坑 1。"""

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = AssignValue(self.data + other.data, (self, other), "+")

        def _backward():
            self.grad = out.grad
            other.grad = out.grad

        out._backward = _backward
        return out


def node_name(v):
    return f"in({v.data:.1f})" if v._op == "" else f"{v._op}({v.data:.1f})"


print("坑 1：同一个 a 被用两次")
a = Value(1.0)
b = a + a
b.backward()
print("用 +=：a.grad =", repr(a.grad))

a2 = AssignValue(1.0)
b2 = a2 + a2
b2.backward()
print("用 =：a.grad =", repr(a2.grad))
print()

print("坑 2：共享的非叶中间节点 u，被 p 和 q 两个分支用到")


def build_shared():
    a = Value(1.0)
    u = a * Value(2.0)
    p = u * Value(3.0)
    q = u * Value(5.0)
    z = p + q
    return a, u, p, q, z


a, u, p, q, z = build_shared()
z.backward()
print("去重后 a.grad =", repr(a.grad), "（z = 6a + 10a = 16a，应为 16.0）")
print("去重后拓扑顺序：", " → ".join(node_name(v) for v in build_topo(z)))
print()

# 错误顺序：先推 p 和 q，再推 u。
# 注意，这里 p.grad 和 q.grad 都还是 0，所以下面三步实际加的都是 0，
# 和"先算下游、再算上游"的正常顺序正好反过来。
a, u, p, q, z = build_shared()
z.grad = 1.0
p._backward()      # u += 3 * 0 = 0   （p.grad 还是 0）
q._backward()      # u += 5 * 0 = 0   （q.grad 还是 0）
u._backward()      # a += 2 * 0 = 0
print("错误顺序（先 p、q 后 u）a.grad =", repr(a.grad))

# 正确顺序：z → p、q → u → a
a, u, p, q, z = build_shared()
z.backward()
print("正确顺序 a.grad =", repr(a.grad))
print()

a, u, p, q, z = build_shared()
z.grad = 1.0
z._backward()      # p.grad = 1, q.grad = 1
p._backward()      # u.grad += 3
q._backward()      # u.grad += 5
print("逐节点手推顺序（z→p→q→u）：u.grad =", repr(u.grad))
print()

print("对照：叶子节点不受顺序影响")
x = Value(2.0)
y = x * 3
z2 = y + x
z2.backward()
print("x.grad =", repr(x.grad), "（x 是叶子，无论什么顺序都是 4.0）")
