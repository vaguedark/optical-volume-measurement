# -*- coding: utf-8 -*-
"""赛题2 入门程序：在图像中找到"红色"区域，标出外框与中心。

这是体积测量项目的第一块砖 —— 先证明"图像 -> 检测 -> 测量"这条链路能跑通，
后面相机标定、激光光条提取都复用这里的读图、掩膜、轮廓三步。

用法（在仓库根目录）::

    python detect_red.py                          # 内置合成图，验证环境
    python detect_red.py --image photo.jpg        # 用真实照片
    python detect_red.py --image photo.jpg --min-area 200 --output out.png

输出：一张标注图（默认 result.png），终端同时打印每块红区的中心、宽高、面积。
"""

import argparse
import os
import sys

import cv2
import numpy as np

# ---------------------------------------------------------------------------
# 可调参数
# 合成图上这组参数必定成功；真实照片受光照、白平衡、噪点影响，大概率要调。
# ---------------------------------------------------------------------------
MIN_AREA_PX = 50.0  # 小于该轮廓面积的区域当噪点丢掉（单位：像素²）

# 红色在 HSV 色相环上跨过 0 点（0 和 180 都是红），所以要分两段取值。
# S（饱和度）和 V（亮度）设下限，是为了排除"灰白/暗红"的干扰像素。
RED_HUE_RANGES = (
    ((0, 100, 100), (10, 255, 255)),
    ((160, 100, 100), (180, 255, 255)),
)


def build_demo_image():
    """造一张 600x400 的白底测试图：左上红块、右下蓝块（方便验证只认红）。"""
    img = np.ones((400, 600, 3), dtype=np.uint8) * 255
    cv2.rectangle(img, (60, 60), (200, 200), (0, 0, 255), -1)    # BGR 红色
    cv2.rectangle(img, (400, 250), (540, 390), (255, 0, 0), -1)  # BGR 蓝色
    return img


def make_red_mask(bgr):
    """返回红色掩膜：红色像素置 255，其余置 0。"""
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
    for low, high in RED_HUE_RANGES:
        mask = cv2.bitwise_or(
            mask,
            cv2.inRange(hsv, np.array(low, np.uint8), np.array(high, np.uint8)),
        )
    return mask


def find_red_regions(mask, min_area=MIN_AREA_PX):
    """找出掩膜里每块连通区域，返回 [(x, y, w, h, area), ...]。"""
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    regions = []
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < min_area:  # 忽略太小的噪点
            continue
        x, y, w, h = cv2.boundingRect(contour)
        regions.append((x, y, w, h, area))
    return regions


def draw_regions(bgr, regions):
    """在图上画绿框和中心点（原地修改，同时返回该图）。"""
    for x, y, w, h, _area in regions:
        cv2.rectangle(bgr, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.circle(bgr, (x + w // 2, y + h // 2), 5, (0, 0, 0), -1)
    return bgr


def main(argv=None):
    parser = argparse.ArgumentParser(description="识别图像中的红色区域并标注")
    parser.add_argument("--image", help="输入图片路径；不填则使用内置合成图")
    parser.add_argument("--output", default="result.png", help="标注结果保存路径（默认 result.png）")
    parser.add_argument(
        "--min-area", type=float, default=MIN_AREA_PX, help="最小轮廓面积（像素²）"
    )
    args = parser.parse_args(argv)

    if args.image:
        img = cv2.imread(args.image)
        if img is None:
            print(f"[错误] 读不到图片：{args.image}", file=sys.stderr)
            return 1
        print(f"输入图片：{args.image}  ({img.shape[1]}x{img.shape[0]})")
    else:
        img = build_demo_image()
        print("未指定 --image，使用内置合成图")

    regions = find_red_regions(make_red_mask(img), min_area=args.min_area)
    print(f"找到 {len(regions)} 块红色区域")
    for index, (x, y, w, h, area) in enumerate(regions, start=1):
        print(
            f"  #{index} 中心 ({x + w // 2}, {y + h // 2})，"
            f"宽 {w} 高 {h}，面积 {area:.0f} 像素"
        )

    draw_regions(img, regions)
    if not cv2.imwrite(args.output, img):
        print(f"[错误] 结果保存失败：{args.output}", file=sys.stderr)
        return 1
    print(f"已保存标注结果：{os.path.abspath(args.output)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
