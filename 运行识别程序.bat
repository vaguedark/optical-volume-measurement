@echo off
cd /d "%~dp0"
echo 正在运行颜色识别程序...
"C:\Users\Huawei\AppData\Local\Programs\Python\Python314\python.exe" detect_red.py
echo.
echo 运行完成！结果已保存为 result.png（就在本文件夹里，双击打开看）。
echo.
pause
