# 光电设计竞赛 · 赛题2：复杂目标物体体积高精度测量

> 用「相机 + 线激光 + 转台」做非接触式三维重建，再积分算体积。
>
> **当前状态：仅完成第 0 步（环境 + 颜色识别链路）。** 相机标定之后的工作全部未开始，
> 进度请以 [里程碑](#里程碑) 表为准，不要按本 README 的标题估工作量。

![运行结果](result.png)

## 快速开始

```bash
pip install -r requirements.txt
python detect_red.py                     # 内置合成图，先验证环境
python detect_red.py --image photo.jpg   # 换成真实照片，红色区域被绿框+黑点标出
```

标注图默认保存为 `result.png`，可用 `--output` 改；噪点过滤阈值用 `--min-area` 调。
Windows 用户也可以双击 `run_detect.bat`（自动找 Python、自动装依赖、原样转发参数）。

## 目录结构

```text
.
├── detect_red.py           # 图像 -> 红色掩膜 -> 轮廓 -> 中心/宽高/面积
├── result.png              # detect_red.py 的标注结果（内置合成图）
├── requirements.txt        # 依赖（版本区间）
├── run_detect.bat          # Windows 一键运行
└── python_learning_plan.md # 赛题2 专属技能路线（图像 / 几何 / 点云 / 串口）
```

## 里程碑

| # | 目标 | 关键技术 | 状态 |
|---|---|---|---|
| 0 | 环境 + 图像链路 | OpenCV、HSV 阈值、轮廓提取 | ✅ 完成 |
| 1 | 相机标定 | 张正友标定、`cv2.calibrateCamera`，重投影误差 < 0.2 px | ⬜ 未开始 |
| 2 | 线激光三角法 | 光平面标定、亚像素光条中心（灰度重心 / Steger） | ⬜ 未开始 |
| 3 | 转台联动 | 步进电机 + pyserial，每 N° 采一帧 | ⬜ 未开始 |
| 4 | 点云拼接 | 已知转角直接旋转拼接、去噪滤波 | ⬜ 未开始 |
| 5 | 体积计算 | 三角网格化 + 散度定理 / 切片积分，排水法对标 | ⬜ 未开始 |
| 6 | 误差分析 | 重复性、反光与深色表面鲁棒性 | ⬜ 未开始 |

目标指标（待实测校准）：相对误差 ≤ 1%，重复性标准差 ≤ 0.5%。

## 环境

| 项 | 版本 |
|---|---|
| Python | 3.14.3（≥ 3.10 可用） |
| opencv-python | 5.1.0（≥ 4.10） |
| numpy | 2.5.5（≥ 1.26） |
| 系统 | Windows；`detect_red.py` 本身跨平台，`run_detect.bat` 仅 Windows |

## 已知限制

- 默认示例用**内置合成图**：HSV 阈值从未在真实光照下验证过，真实图片需要调 `RED_HUE_RANGES` 与 `--min-area`。
- 只识别「红色」单一颜色，仅用于打通链路，不是赛题的检测方案。
- 体积测量相关代码（标定 / 激光 / 重建 / 积分）尚未开始。

## 参考

- 张正友标定法：Zhang, Z. *A Flexible New Technique for Camera Calibration*, TPAMI 2000.
- 亚像素光条中心：Steger, C. *An Unbiased Detector of Curvilinear Structures*, TPAMI 1998.
- 赛题原文链接：（待补充）

## License

[MIT](LICENSE)
