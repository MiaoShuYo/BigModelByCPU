"""step4_graph.py｜第 04 课第四步：把计算拆成节点，按依赖顺序算一遍。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step4_graph.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

area = 100.0
w = 2.5
b = 35.0
label = 298.0

# 一个节点一个节点地算，后面的节点依赖前面的值
product = area * w
prediction = product + b
err = prediction - label

print("按依赖顺序，一个一个节点地算：")
print(f"  面积 × w    = {area:.0f} × {w} = {product:.0f}")
print(f"  乘积 + b    = {product:.0f} + {b:.0f} = {prediction:.0f}")
print(f"  预测 − 标签 = {prediction:.0f} − {label:.0f} = {err:.0f}")
print()
print("把这三个值和第 01 课对一对，看是不是同一套数。")
