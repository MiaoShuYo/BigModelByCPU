# L02 教学代码｜Python 必备语法

本目录是第 02 课的四段示例代码与数据文件，配合 `course/L02/lecture.md` 使用。

## 环境要求

- Python 3.11 及以上（本目录在 3.13.3 上实测）。
- 只用标准库（`csv`、`pathlib`、`sys`），不安装第三方包，不需要联网，不需要 GPU。
- Windows、macOS、Linux 均可运行。

## 目录结构

```text
projects/L02/
├── data/
│   └── house_prices.csv
├── step1_variables.py
├── step2_list_loop.py
├── step3_function.py
├── step4_read_csv.py
└── README.md
```

## 运行方法

进入本目录后依次运行：

```powershell
python step1_variables.py
python step2_list_loop.py
python step3_function.py
python step4_read_csv.py
```

macOS / Linux 上把 `python` 换成 `python3`。四个脚本互不依赖，任何一个都能单独运行，退出码都是 0。

`step4_read_csv.py` 用脚本自己的位置找数据文件，所以也可以从别的目录运行：

```powershell
python D:\Project\大模型悬链CPU\projects\L02\step4_read_csv.py
```

## 数据文件

`data/house_prices.csv` 是虚构的 8 套房子，两列：

| 列名 | 含义 | 单位 |
| --- | --- | --- |
| `area` | 面积 | 平米 |
| `price` | 成交价 | 万元 |

文件以 UTF-8 保存，第一行是表头，8 行数据。数据只用来讲语法，不代表真实市场。

## 预期输出

`step1_variables.py`：

```text
面积：55 平米
成交价：172 万元
每平米单价：3.13 万元
area 的类型是 <class 'int'>
unit_price 的类型是 <class 'float'>
name 是 <class 'str'>，is_expensive 是 <class 'bool'>
prices 现在是 [172, 188, 219]
alias  现在是 [172, 188, 219]
```

`step2_list_loop.py`：

```text
一共 8 套房子
第一套面积：55 平米
最后一套面积：140 平米
前三套面积：[55, 60, 72]
第 2 到第 4 套面积：[60, 72, 88]
追加一套之后一共 9 套，最后一套面积 150 平米
前 8 套总价：2169 万元
前 8 套里成交价超过 300 万的有 3 套
第 0 号（从 0 开始）：面积 55 平米
第 1 号（从 0 开始）：面积 60 平米
第 2 号（从 0 开始）：面积 72 平米
```

`step3_function.py`：

```text
总价：2169 万元
总面积：743 平米
每平米均价：2.92 万元
函数里其实算出了 2169
忘了写 return 的函数，调用处拿到的是：None
```

`step4_read_csv.py`：

```text
表头是：['area', 'price']
读入 8 套房
每平米均价：2.92 万元
最贵的一套：面积 140 平米，成交价 395 万元
报告：共 8 套房，总面积 743 平米，成交价合计 2169 万元，每平米均价 2.92 万元，最贵一套 140 平米、395 万元。
```

## 两个容易改坏的地方

- 打开 CSV 要写全 `open(path, encoding="utf-8", newline="")`。`newline=""` 是 `csv` 模块的要求，少写在 Windows 上可能多出空行或解析异常。
- 路径用 `Path(__file__).with_name("data") / "house_prices.csv"`。`with_name()` 只能放文件名，写成 `"data/house_prices.csv"` 会抛 `ValueError`，目录要用 `/` 拼。

## 已验证与未验证

- 已验证：本机 Windows 11 + Python 3.13.3，四个脚本退出码均为 0，从 `C:\` 等其它目录运行 `step4_read_csv.py` 也正常。
- 未验证：macOS / Linux 实跑。
