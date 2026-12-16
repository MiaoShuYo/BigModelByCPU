"""trainer.py｜训练器：纯函数库，只负责算，不打印、不读写文件。

第 01 到 08 课用过的动作全在这里：读数据、算误差、算梯度、训练循环、批量预测。
入口脚本和预测脚本都从这里取函数，三份文件各管一件事。
"""

import csv
from pathlib import Path

import numpy as np


def load_house_data(path):
    """读 CSV，返回两个 (8,1) 数组：面积、价格。"""
    areas = []
    prices = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)  # 跳过表头 area,price
        for row in reader:
            areas.append([float(row[0])])
            prices.append([float(row[1])])
    return np.array(areas), np.array(prices)


def mse(areas, prices, w, b):
    """给定一组 (w, b)，算这批房子的均方误差。"""
    err = areas * w + b - prices
    return float(np.mean(err * err))


def gradients(areas, prices, w, b):
    """返回 w 和 b 的梯度 (gw, gb)，两条式子沿用第 07 课。"""
    err = areas * w + b - prices
    gw = 2 * np.mean(err * areas)  # 逐元素乘（第 03 课），不是矩阵乘
    gb = 2 * np.mean(err)
    return gw, gb


def train(areas, prices, w0, b0, lr, tol, cap=500000):
    """跑完整训练循环，返回 (steps, w, b, final_mse)。

    final_mse 是停止那一步、当前参数对应的损失，不是上一轮缓存的值。
    """
    w = w0
    b = b0
    steps = 0
    prev = mse(areas, prices, w, b)
    while steps < cap:
        gw, gb = gradients(areas, prices, w, b)
        w = w - lr * gw
        b = b - lr * gb
        cur = mse(areas, prices, w, b)
        steps += 1
        if abs(prev - cur) < tol:
            return steps, w, b, cur
        prev = cur
    return steps, w, b, cur


def predict(areas, w, b):
    """用一组 (w, b) 给面积数组算预测价，返回同样形状的 (n,1) 数组。"""
    return areas * w + b
