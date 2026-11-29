"""toy_predict.py｜第 01 课：房屋面积 → 房价。

只使用 Python 标准库。它不会“自动学习”：程序把你手写的几组参数
（w 和 b）挨个试一遍，让你看到一件事——

    参数变了 → 预测变了 → 误差变了

用法（在本文件所在目录执行）：
    python toy_predict.py
"""

import sys

# Windows 下把输出重定向到文件或管道时，Python 会按系统默认编码（可能是 GBK）写中文，
# 换个工具打开就成了乱码。这里统一成 UTF-8，让终端里看到的内容和讲义一致。
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

# 训练数据：每条是 (面积/平米, 成交价/万元)。
# 这 5 条是上课编的数字，不是真实房价，也不必和任何市场对得上。
TRAINING_DATA = [
    (55.0, 172.0),
    (72.0, 219.0),
    (88.0, 262.0),
    (105.0, 301.0),
    (128.0, 352.0),
]

# 一组参数就是 (w, b)，预测 = w * 面积 + b。
# 下面 5 组全是“人手动写的”，程序不会自己判断该往哪边调。
PARAM_CANDIDATES = [
    (0.5, 0.0),
    (1.5, 0.0),
    (2.0, 20.0),
    (2.5, 35.0),
    (2.8, 35.0),
]

# 一套不在训练数据里的房子：面积 100 平米，真实成交价 298 万元。
# 真实成交价在这里扮演“标签”，用参数算出来的数是“预测”。
TARGET_AREA = 100.0
TARGET_LABEL = 298.0

# 试完上面几组之后，人决定保留这一组继续用（同样是选的，不是程序算出来的）
CHOSEN_W = 2.5
CHOSEN_B = 35.0

# 待预测的另一套房子，只用来演示“参数固定之后只做预测”
NEW_AREA = 140.0


def predict(area, w, b):
    """用当前参数给一套房子估价。"""
    return w * area + b


def signed_error(prediction, label):
    """误差 = 预测 - 标签。正数表示估高了，负数表示估低了。"""
    return prediction - label


def describe(error):
    if error > 0:
        return "高估"
    if error < 0:
        return "低估"
    return "刚好"


def print_house(area, label, prediction):
    error = signed_error(prediction, label)
    print(
        f"  面积 {area:.1f} 平米 → 预测 {prediction:.1f} 万元，"
        f"标签 {label:.1f} 万元，误差 {error:+.1f} 万元（{describe(error)}）"
    )
    return error


def main():
    print("=" * 52)
    print("第 01 课｜玩具预测：用两个参数给房子估价")
    print("=" * 52)

    print("训练数据（面积 / 成交价），共 %d 条：" % len(TRAINING_DATA))
    for area, label in TRAINING_DATA:
        print(f"  {area:.1f} 平米 → {label:.1f} 万元")
    print("（这 5 条是教学虚构数据，真实数据怎么来见讲义第二节）")
    print()

    print("一、同一套待估价的房子，换 %d 组参数" % len(PARAM_CANDIDATES))
    print(f"    待估价房子：面积 {TARGET_AREA:.1f} 平米，真实成交价（标签）{TARGET_LABEL:.1f} 万元")
    for w, b in PARAM_CANDIDATES:
        prediction = predict(TARGET_AREA, w, b)
        error = signed_error(prediction, TARGET_LABEL)
        print(
            f"  w={w:.1f}  b={b:.1f}  →  预测 {prediction:6.1f} 万元，"
            f"误差 {error:+7.1f} 万元（{describe(error)}）"
        )
    print()

    # 人看完上面几组之后，保留这一组继续用
    w, b = CHOSEN_W, CHOSEN_B

    print(f"二、把参数定为 w={w:.1f}、b={b:.1f}，再看 5 条训练数据")
    over = under = exact = 0
    for area, label in TRAINING_DATA:
        error = print_house(area, label, predict(area, w, b))
        if error > 0:
            over += 1
        elif error < 0:
            under += 1
        else:
            exact += 1
    print(f"  小计：高估 {over} 条，低估 {under} 条，刚好 {exact} 条。")
    print("  同一组参数不可能让每条都准——误差是按“这一套房子”算的。")
    print()

    print(f"三、参数固定之后“使用模型”：再估一套新房子（面积 {NEW_AREA:.1f} 平米）")
    prediction = predict(NEW_AREA, w, b)
    print(f"  预测 = {w:.1f} × {NEW_AREA:.1f} + {b:.1f} = {prediction:.1f} 万元")
    print("  这套新房子没有标签，所以算不出误差——这正是“使用模型”的样子：")
    print("  参数固定，只做预测，不再比较、也不再调整。")
    print()
    print("=" * 52)
    print("观察点什么")
    print("=" * 52)
    print("1. 第一段里，误差从很大的负数慢慢靠近 0，又越过 0 变成正数。")
    print("   参数调得太小、太大都不好，中间那组更接近。")
    print("2. 第二段里，同一组 w 和 b，对 5 套房子的误差并不一样。")
    print("3. 这个脚本不会自己调参数：所有 w、b 都是人写死在 PARAM_CANDIDATES 里的。")
    print("   让参数自动变好，是后面几课的事。")
    print()
    print("动手试试：把 PARAM_CANDIDATES 里的数字改掉再运行，看预测和误差怎么跟着变。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
