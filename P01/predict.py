"""predict.py｜预测脚本：只读参数文件，不重新训练。"""

import sys
from pathlib import Path

import numpy as np

from trainer import load_house_data, predict

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "house_prices.csv"
PARAMS = BASE / "model_params.txt"
OUT = BASE / "output"


def read_params(path):
    """从参数文件读出 w 和 b，文件缺失或格式不对时给一句人话。"""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("还没有参数文件，请先运行 run_training.py 完成训练")
        raise SystemExit(1)
    values = {}
    for line in text.splitlines():
        if "=" in line:
            key, num = line.split("=", 1)
            values[key.strip()] = float(num)
    if "w" not in values or "b" not in values:
        print("参数文件格式不对，请重新运行 run_training.py")
        raise SystemExit(1)
    return values["w"], values["b"]


w, b = read_params(PARAMS)
areas, prices = load_house_data(DATA)
y_hat = predict(areas, w, b)

print(f"读取参数：w = {w:.6f}，b = {b:.6f}")
print("训练集预测：")
print("  面积     预测     实际       差")
diffs = []
for i in range(len(areas)):
    area = areas[i, 0]
    pred = y_hat[i, 0]
    actual = prices[i, 0]
    diff = pred - actual
    diffs.append(abs(diff))
    print(f"{area:6.1f}  {pred:8.2f}  {actual:7.1f}  {diff:+8.2f}")
print(f"平均绝对误差：{np.mean(diffs):.4f} 万元")

new_areas = np.array([[75.0], [100.0], [120.0]])
new_pred = predict(new_areas, w, b)
print("新样本预测：")
for area, pred in zip(new_areas.ravel(), new_pred.ravel()):
    print(f"{area:6.1f}  {pred:8.2f}")

OUT.mkdir(parents=True, exist_ok=True)
lines = ["area  predict  actual  diff"]
for i in range(len(areas)):
    lines.append(
        f"{areas[i, 0]:5.1f}  {y_hat[i, 0]:7.2f}  {prices[i, 0]:6.1f}  {y_hat[i, 0] - prices[i, 0]:+6.2f}"
    )
for area, pred in zip(new_areas.ravel(), new_pred.ravel()):
    lines.append(f"{area:5.1f}  {pred:7.2f}  {'-':>6}  {'-':>6}")
(OUT / "predictions.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("预测结果已写入 output/predictions.txt")
