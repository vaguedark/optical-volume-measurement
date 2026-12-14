# 赛题2 · 技能路线（已会 C 语言版）

> 目标：把「C 语言」换成 Python，再补三块能力 —— **图像、几何、硬件**。
> 只学这些够用，别按"学完 Python"的通用路线走，那会浪费两个月。

## 一、C → Python 语法替换（约 1 周）

| Python | 对应 C |
|---|---|
| `print()` | `printf` |
| `int/float/str/bool` | `int/float/char[]` |
| `if / elif / else` | `if / else if / else` |
| `for / while` | `for / while` |
| `def` 函数 | 自定义函数 |
| `list` / `dict` | 数组 / 自己写哈希表 |
| 缩进分层 | 大括号 `{}` |

Python 省心的地方：不用分号、不用声明类型、不用管内存、列表随便增删。

## 二、图像：numpy + OpenCV（约 1–2 周）

- **numpy**：数组创建、`shape`、切片、广播、`np.zeros` / `np.ones`；
  `np.linalg.solve/lstsq/svd` —— 标定与拟合离不了，重点学。
- **OpenCV**：`imread/imshow/imwrite`、`cvtColor`、`inRange`、`findContours` /
  `drawContours`、`VideoCapture`（接摄像头）、`calibrateCamera`（第 1 步就要用）。
- 先读 `detect_red.py`：它已经覆盖了上面一半的 API。

## 三、几何与标定（约 2–3 周，卡脖子）

- 针孔相机模型：内参矩阵、畸变系数、像素坐标 ↔ 相机坐标。
- 张正友标定：单应矩阵、重投影误差、标定板姿态。
- 最小二乘拟合平面 / 直线（光平面标定要用）。
- 三维旋转与平移：`R`、`t`、齐次坐标，转台转角的旋转矩阵。

## 四、点云与体积（约 1–2 周）

- 点云读写与显示：Open3D（或 `scipy.spatial` + matplotlib）。
- 体素降采样、统计滤波去噪。
- 三角网格化，再用**散度定理**或**切片积分**算体积；注意开放表面必须先补面。

## 五、硬件与实验（约 1–2 周）

- `pyserial` 串口通信：控制步进电机、读取角度。
- 相机曝光 / 增益 / 白平衡对光条提取的影响。
- 标定板、量块、排水法（做真值对标）。

## 暂时不用学

装饰器、元类、异步、网络编程、数据库、Web 框架（Django/Flask）、GUI 框架
（除非要做展示界面）。

注意：**"完全不用 OOP"是错的** —— 后面写 `Camera` / `Turntable` 类会用到最基础的对象与类，
学到"会用 `class` 包数据和方法"即可，不必学设计模式。

## 学习方式

- 每个知识点写 20~50 行小程序跑通，别只看视频。
- 语法查官方文档，或菜鸟教程（runoob）。
- 卡住时把**完整报错 + 复现代码**贴出来问 AI 助手，要求它先解释原因再给改法，
  否则下次遇到同类问题还是不会。
