"""第 12 课内核：一个极简的 Value 类。

一个 Value 装四样东西：data 是数值，grad 是梯度，_children 是它从谁来的，
_backward 是它对子节点怎么传梯度。加减乘和 ReLU 在计算时顺手把局部导数记下来，
最后从结果出发按拓扑顺序倒着走一遍。
"""


class Value:
    """一个数，加上梯度，再加上它从谁来的。"""

    __slots__ = ("data", "grad", "_children", "_op", "_backward")

    def __init__(self, data, _children=(), _op=""):
        self.data = float(data)          # 数值统一转成 float
        self.grad = 0.0                  # 梯度先置 0
        self._children = tuple(_children)  # 它由哪些节点算出来
        self._op = _op                   # 这个节点做了什么运算
        self._backward = lambda: None    # 叶子节点没有要往回传的

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other), "+")

        def _backward():
            # 加法对两个输入的局部导数都是 1，各自累加上游梯度
            self.grad += out.grad
            other.grad += out.grad

        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other), "*")

        def _backward():
            # 乘法对 self 的局部导数是 other.data，对 other 是 self.data
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad

        out._backward = _backward
        return out

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def __pow__(self, other):
        assert isinstance(other, (int, float))
        out = Value(self.data ** other, (self,), f"**{other}")

        def _backward():
            # 幂函数对 self 的局部导数是 other * self.data**(other-1)
            self.grad += other * (self.data ** (other - 1)) * out.grad

        out._backward = _backward
        return out

    def relu(self):
        out = Value(max(0.0, self.data), (self,), "relu")

        def _backward():
            # 正区导数 1，负区导数 0，正好是 L11 的那一刀
            if self.data > 0.0:
                self.grad += out.grad

        out._backward = _backward
        return out

    def backward(self):
        topo = build_topo(self)
        self.grad = 1.0
        for v in reversed(topo):
            v._backward()


def build_topo(root):
    """返回拓扑顺序：每个节点都在它的使用者之前出现。"""
    topo = []
    visited = set()

    def walk(v):
        if v not in visited:
            visited.add(v)
            for child in v._children:
                walk(child)
            topo.append(v)

    walk(root)
    return topo


if __name__ == "__main__":
    a = Value(2.0)
    b = Value(-3.0)
    c = Value(10.0)
    e = a * b
    d = e + c
    f = Value(-2.0)
    L = d * f
    L.backward()
    print(f"L.data = {L.data:.6f}, a.grad = {a.grad:.6f}")
