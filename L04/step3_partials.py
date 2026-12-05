"""step3_partials.py｜第 04 课第三步：两个旋钮，各自看变化率。

运行方式（在装了 numpy 的虚拟环境里）：
    .venv\\Scripts\\python.exe step3_partials.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

AREA = 100.0   # 面积
W = 2.5        # 每平米单价，参数之一
B = 35.0       # 固定调整量，参数之二
LABEL = 298.0  # 真实成交价
H = 0.0001     # 挪一点点，就用这个步长


def error(w, b):
    """预测减标签，带符号的误差。"""
    return w * AREA + b - LABEL


print(f"面积 {AREA:.0f} 平米，w = {W}，b = {B:.0f}，标签 {LABEL:.0f}")
print(f"预测 = {W * AREA + B:.0f} 万，误差 = {error(W, B):.0f} 万")
print()

# 固定 b，只让 w 挪一点点：误差的变化量除以步长
num_dw = (error(W + H, B) - error(W, B)) / H
# 固定 w，只让 b 挪一点点
num_db = (error(W, B + H) - error(W, B)) / H

print(f"∂e/∂w 数值差分：{num_dw:.4f}   精确值：{AREA:.1f}")
print(f"∂e/∂b 数值差分：{num_db:.4f}   精确值：1.0")
print()
print(f"梯度就是这两个偏导排成一排：({AREA:.0f}, 1)")
print("两个分量都是正的，说明 w 或 b 往大调，都会把误差往大推。")
print("现在误差是 -13，估低了，正好需要往大推一点，让它靠近 0。")
print("每次推多少、推几轮，是第 07 课的事。")
