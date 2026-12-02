"""step3_function.py｜第 02 课第三步：把重复逻辑收进函数。

运行方式：
    python step3_function.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

areas = [55, 60, 72, 88, 95, 105, 128, 140]
prices = [172, 188, 219, 262, 280, 301, 352, 395]


def total(numbers):
    """把一串数字加起来，把结果交回给调用它的地方。"""
    result = 0
    for n in numbers:
        result = result + n
    return result


def average_price_per_sqm(areas, prices):
    """每平米均价：总价之和 ÷ 面积之和。"""
    return total(prices) / total(areas)


def total_without_return(numbers):
    """故意不写 return，看看调用处会拿到什么。"""
    result = 0
    for n in numbers:
        result = result + n
    print(f"函数里其实算出了 {result}")


print(f"总价：{total(prices)} 万元")
print(f"总面积：{total(areas)} 平米")
print(f"每平米均价：{average_price_per_sqm(areas, prices):.2f} 万元")

print(f"忘了写 return 的函数，调用处拿到的是：{total_without_return(prices)}")
