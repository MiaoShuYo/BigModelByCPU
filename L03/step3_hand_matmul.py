"""step3_hand_matmul.py｜第 03 课第三步：用纯 Python 循环手写矩阵乘法。

运行方式（不需要 numpy，用哪个解释器都行）：
    python step3_hand_matmul.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")  # 让中文在终端、管道、文件里显示一致

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]


def zeros(rows, cols):
    """造一个 rows 行 cols 列、全是 0 的二维列表，用来装结果。"""
    result = []
    for i in range(rows):
        line = []
        for j in range(cols):
            line.append(0)
        result.append(line)
    return result


def multiply(a, b):
    """行乘列：左矩阵的每一行，和右矩阵的每一列，乘完加起来。"""
    rows = len(a)
    cols = len(b[0])
    inner = len(b)
    result = zeros(rows, cols)
    for i in range(rows):
        for j in range(cols):
            for k in range(inner):
                result[i][j] = result[i][j] + a[i][k] * b[k][j]
    return result


# 先按行乘列把四格算出来，和纸上过程一一对应
print("第一行第一列：1*5 + 2*7 =", 1 * 5 + 2 * 7)
print("第一行第二列：1*6 + 2*8 =", 1 * 6 + 2 * 8)
print("第二行第一列：3*5 + 4*7 =", 3 * 5 + 4 * 7)
print("第二行第二列：3*6 + 4*8 =", 3 * 6 + 4 * 8)

# 循环版把上面的过程交给三重循环
C = multiply(A, B)
print(f"循环版结果：{C}")
