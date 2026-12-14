@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

rem ---- 找到 Python：优先 PATH 里的 python，其次 py -3 ----
set "PY="
where python >nul 2>nul
if not errorlevel 1 set "PY=python"
if not defined PY (
    where py >nul 2>nul
    if not errorlevel 1 set "PY=py -3"
)
if not defined PY (
    echo [ERROR] Python not found. Install it and tick "Add Python to PATH".
    pause
    exit /b 1
)

rem ---- 检查依赖，缺了就装 ----
%PY% -c "import cv2, numpy" >nul 2>nul
if errorlevel 1 (
    echo Missing opencv-python / numpy, installing ...
    %PY% -m pip install -r requirements.txt
    if errorlevel 1 goto :fail
)

rem ---- 运行，额外参数原样转发，例如 --image photo.jpg ----
%PY% detect_red.py %*
if errorlevel 1 goto :fail

echo.
echo Done. Result saved to result.png
pause
exit /b 0

:fail
echo.
echo [FAILED] See the error above.
pause
exit /b 1
