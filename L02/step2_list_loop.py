"""step2_list_loop.py｜第 02 课第二步：列表装数据，循环做重复的事。

运行方式：
    python step2_list_loop.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

# 两个列表分别装 8 套房子的面积和成交价，顺序一一对应
areas = [55, 60, 72, 88, 95, 105, 128, 140]
prices = [172, 188, 219, 262, 280, 301, 352, 395]

print(f"一共 {len(areas)} 套房子")
print(f"第一套面积：{areas[0]} 平米")
print(f"最后一套面积：{areas[-1]} 平米")
print(f"前三套面积：{areas[:3]}")
print(f"第 2 到第 4 套面积：{areas[1:4]}")

# append 把新元素加到末尾，列表本身被改了
areas.append(150)
prices.append(430)
print(f"追加一套之后一共 {len(areas)} 套，最后一套面积 {areas[-1]} 平米")

# 累加：先准备一个 0，再让循环把每个数加进去
total = 0
for p in prices[:8]:
    total = total + p
print(f"前 8 套总价：{total} 万元")

# 筛选：只看成交价超过 300 万的
expensive = 0
for p in prices[:8]:
    if p > 300:
        expensive = expensive + 1
print(f"前 8 套里成交价超过 300 万的有 {expensive} 套")

# range(3) 给出 0、1、2，不包含 3
for i in range(3):
    print(f"第 {i} 号（从 0 开始）：面积 {areas[i]} 平米")
