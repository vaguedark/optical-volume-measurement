# AGENTS.md

给 AI 编程助手（Claude Code / Codex / Cursor / Hermes 等）在本仓库工作时的说明与约定。

## 项目是什么

- **赛题**：第十五届全国大学生光电设计竞赛 · 赛题2「复杂目标物体体积高精度测量」
- **目标**：设计一套低成本、高精度、非接触式的三维体积测量系统
- **技术路线**：相机 + 线激光 + 转台 → 激光三角法 / 结构光 → 三维重建 → 体积计算
- **仓库**：https://github.com/vaguedark/optical-volume-measurement

## 项目背景

- 负责人：舒静懿，中央民族大学光电专业大二学生，编程/单片机零基础
- 指导老师：高文焱（理学院副教授，激光增材制造 / 激光清洗 / 超快激光精密加工方向）
- 沟通语言：简体中文；用户非技术背景，需要逐步、用大白话解释，忌堆砌术语

## 环境（重要，避免踩坑）

- **Python**：使用系统 Python 3.14，路径
  `C:\Users\Huawei\AppData\Local\Programs\Python\Python314\python.exe`
  （OpenCV、numpy 已装在此 Python，**不是** Hermes venv）
- **装依赖用清华镜像**：
  `python -m pip install <包名> -i https://pypi.tuna.tsinghua.edu.cn/simple`
- ⚠️ **PYTHONPATH 污染**：Hermes 终端会话会注入 PYTHONPATH，操作 Python 3.14 时加 `PYTHONPATH=` 前缀清空，否则会错装到 venv
- ⚠️ **GitHub 直连被墙**（间歇性）：本机 git 已配代理 `http://127.0.0.1:7897`（Clash 类本地代理），推拉必须走它
- **系统**：Windows，终端为 git-bash（MSYS，POSIX 语法）

## 运行与验证

- 装依赖：`PYTHONPATH= "C:\...\Python314\python.exe" -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`
- 合成图（先验证环境）：`PYTHONPATH= "C:\...\Python314\python.exe" detect_red.py`
- 真实照片：`... detect_red.py --image 照片.jpg --output out.png`，噪点多时加 `--min-area 200`
- 或 Windows 下直接双击 `run_detect.bat`（旧名 `运行识别程序.bat` 已废弃）
  —— bat 不再写死本机 Python 路径，会自动找 `python` / `py -3`，缺依赖自动装
- 本仓库当前无测试套件；改动后的最低验证：跑一遍 `detect_red.py`，
  终端应出现「找到 1 块红色区域 ... 中心 (130, 130)」，且 `result.png` 被重新生成；
  再用 `git status` / `git check-ignore` 确认没有多余产物入库

## 学习路线（赛题二，按顺序）

1. Python 基础（C → Python 迁移）
2. OpenCV 图像处理
3. 相机标定（张正友标定法）
4. 激光三角法 / 结构光
5. 三维重建（点云）
6. 体积计算与误差分析

## 硬件规划（后续购买）

USB 相机 + 低功率线激光 + 步进电机转台 + 3D 打印结构件 + 棋盘格标定板，总预算约几百元。

## 约定

- 代码注释、README、commit message 一律用中文
- 面向零基础：代码写清注释，解释用大白话，不做无谓重构
- 不引入未说明的依赖；新增依赖要同步写进 README
