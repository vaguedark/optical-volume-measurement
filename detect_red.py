# -*- coding: utf-8 -*-
"""
第一个 OpenCV 程序：识别颜色（找到图中的红色方块）
这是赛题二的第一块砖 —— 因为比赛里，车/相机要先能"认出"东西，
第一步就是学会用颜色来区分物体。

运行方式：python detect_red.py
结果会生成一张 result.png，里面红色方块被绿色框框住了。
"""
import cv2
import numpy as np

# 1. 生成一张测试图：白底，左上角一个红色方块，右下角一个蓝色方块
img = np.ones((400, 600, 3), dtype=np.uint8) * 255  # 400 高 x 600 宽，全白
cv2.rectangle(img, (60, 60), (200, 200), (0, 0, 255), -1)    # 红色方块 (BGR)
cv2.rectangle(img, (400, 250), (540, 390), (255, 0, 0), -1)  # 蓝色方块

# 2. 把图从 BGR 转成 HSV（识别颜色用 HSV 最稳，不受光线明暗干扰）
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# 3. 定义"红色"在 HSV 里的范围（红色在色相环上是绕圈的，所以分两段）
lower_red1 = np.array([0, 100, 100])
upper_red1 = np.array([10, 255, 255])
lower_red2 = np.array([160, 100, 100])
upper_red2 = np.array([180, 255, 255])

# 4. 做一个"掩膜"：凡是红色的像素留下，其余变黑
mask = cv2.inRange(hsv, lower_red1, upper_red1) | cv2.inRange(hsv, lower_red2, upper_red2)

# 5. 找到红色区域的轮廓（轮廓 = 一块连在一起的区域）
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

print(f"找到了 {len(contours)} 块红色区域\n")

# 6. 把每块红色区域用绿色框框出来，并标出中心点
for c in contours:
    area = cv2.contourArea(c)
    if area < 50:  # 忽略太小的噪点
        continue
    x, y, w, h = cv2.boundingRect(c)
    cx, cy = x + w // 2, y + h // 2  # 中心坐标
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)  # 画绿框
    cv2.circle(img, (cx, cy), 5, (0, 0, 0), -1)                  # 标黑点
    print(f"  红色区域：中心 ({cx}, {cy})，宽 {w} 高 {h}，面积 {area:.0f} 像素")

# 7. 保存结果图，方便你看
cv2.imwrite("result.png", img)
print("\n已保存结果到 result.png —— 打开看，红色方块应该被绿色框住了。")
