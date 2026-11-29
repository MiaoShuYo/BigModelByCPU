"""env_check.py｜第 01 课的第一个脚本：确认 Python 装好了，而且是我以为的那个。

只使用 Python 标准库，不联网，不需要安装任何第三方包。

用法（在本文件所在目录执行）：
    python env_check.py
"""

import os
import platform
import sys

# Windows 下把输出重定向到文件或管道时，Python 会按系统默认编码（可能是 GBK）写中文，
# 换个工具打开就成了乱码。这里统一成 UTF-8，让终端里看到的内容和讲义一致。
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

# 本课脚本按 Python 3.11 及以上编写；版本偏低只提醒，不阻止运行
MIN_VERSION = (3, 11)


def show(label, value):
    """按“标签：值”的格式打印一行。

    不用空格对齐，是因为中英文混排时字符宽度不同，对齐反而更乱。
    """
    print(f"{label}：{value}")


def main():
    print("-" * 46)
    print("Python 环境自检（第 01 课）")
    print("-" * 46)

    version = sys.version_info
    version_text = f"{version.major}.{version.minor}.{version.micro}"
    show("Python 版本", version_text)

    # 出现“命令能用但结果不对”时，先看这一行指向哪个解释器
    show("解释器路径", sys.executable)
    show("操作系统", f"{platform.system()} {platform.release()} {platform.machine()}")
    show("64 位", "是" if sys.maxsize > 2 ** 32 else "否")

    # sys.prefix 与 base_prefix 不同，说明当前解释器来自虚拟环境
    # （激活算“在环境内”，直接用 .venv 里的解释器跑也算“在环境内”）
    in_venv = sys.prefix != sys.base_prefix
    show("虚拟环境", "在虚拟环境内" if in_venv else "不在虚拟环境内（用系统 Python，本课脚本照跑）")

    # “找不到文件”类错误，多半是当前目录和脚本目录不是一个地方
    here = os.path.dirname(os.path.abspath(__file__))
    show("脚本所在目录", here)
    show("当前工作目录", os.getcwd())
    if os.path.normcase(here) != os.path.normcase(os.getcwd()):
        print("提示：当前目录不是脚本所在目录。读文件时会踩坑，运行前请先切换到脚本目录。")

    encoding = getattr(sys.stdout, "encoding", None)
    show("输出编码", encoding or "未知")
    print("-" * 46)

    if version[:2] < MIN_VERSION:
        print(f"提示：建议使用 Python 3.11 及以上；当前是 {version_text}，本课脚本通常仍可运行。")
    else:
        print("结论：版本满足本课要求，可以继续运行 toy_predict.py。")
    print("-" * 46)
    return 0


if __name__ == "__main__":
    sys.exit(main())
