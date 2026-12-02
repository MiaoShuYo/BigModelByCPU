"""step4_read_csv.py｜第 02 课第四步：从文件里读数据，算出结果。

运行方式（在任意目录都行，脚本按自己的位置找数据文件）：
    python step4_read_csv.py
"""

import csv
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

# 脚本自己的位置 → 同目录下的 data 文件夹 → 数据文件
# 只用 with_name 换文件名，目录用 / 拼
DATA = Path(__file__).with_name("data") / "house_prices.csv"


def load_house_data(path):
    """读 CSV，返回两个列表：面积、价格。"""
    areas = []
    prices = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)  # 第一行是表头，取出来丢掉
        print(f"表头是：{header}")
        for row in reader:  # 每一行都是一个字符串列表
            areas.append(float(row[0]))
            prices.append(float(row[1]))
    return areas, prices


def total(numbers):
    """把一串数字加起来。"""
    result = 0
    for n in numbers:
        result = result + n
    return result


def average_price_per_sqm(areas, prices):
    """每平米均价：总价之和 ÷ 面积之和。"""
    return total(prices) / total(areas)


def most_expensive(areas, prices):
    """找出成交价最高的那一套，返回它的面积和价格。"""
    best = 0
    for i in range(len(prices)):
        if prices[i] > prices[best]:
            best = i
    return areas[best], prices[best]


areas, prices = load_house_data(DATA)
print(f"读入 {len(areas)} 套房")
print(f"每平米均价：{average_price_per_sqm(areas, prices):.2f} 万元")

best_area, best_price = most_expensive(areas, prices)
print(f"最贵的一套：面积 {best_area:.0f} 平米，成交价 {best_price:.0f} 万元")

print(
    f"报告：共 {len(areas)} 套房，总面积 {total(areas):.0f} 平米，"
    f"成交价合计 {total(prices):.0f} 万元，每平米均价 "
    f"{average_price_per_sqm(areas, prices):.2f} 万元，最贵一套 "
    f"{best_area:.0f} 平米、{best_price:.0f} 万元。"
)
