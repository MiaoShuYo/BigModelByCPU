"""step1_variables.py｜第 02 课第一步：变量只是名字。

运行方式：
    python step1_variables.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

# area 和 price 是名字，分别贴在 55 和 172 这两个整数上
area = 55
price = 172

# 两个整数相除，结果变成浮点数（带小数）
unit_price = price / area

print(f"面积：{area} 平米")
print(f"成交价：{price} 万元")
print(f"每平米单价：{unit_price:.2f} 万元")

# type() 告诉你这个名字贴着的值是什么类型
print(f"area 的类型是 {type(area)}")
print(f"unit_price 的类型是 {type(unit_price)}")

name = "阳光小区"
is_expensive = price > 300
print(f"name 是 {type(name)}，is_expensive 是 {type(is_expensive)}")

# 名字不是盒子：两个名字可以贴在同一个列表上，改一个，另一个也看到变化
# （列表下一节细讲，这里只看“名字”这件事）
prices = [172, 188]
alias = prices
alias.append(219)
print(f"prices 现在是 {prices}")
print(f"alias  现在是 {alias}")
