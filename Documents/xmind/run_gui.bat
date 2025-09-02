@echo off
REM XMind to Markdown 转换器 - GUI 启动脚本 (Windows)
REM 双击此文件即可运行图形界面版本

REM 切换到脚本目录
cd /d "%~dp0"

REM 检查 Python 是否可用
python --version >nul 2>&1
if %errorlevel% neq 0 (
    python3 --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo 错误: 未找到 Python 解释器
        echo 请安装 Python 3
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=python3
    )
) else (
    set PYTHON_CMD=python
)

REM 检查依赖是否已安装
echo 检查依赖...
%PYTHON_CMD% -c "import xmindparser, tkinter" >nul 2>&1
if %errorlevel% neq 0 (
    echo 正在安装依赖...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo 依赖安装失败，请手动运行: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

REM 运行 GUI 程序
echo 启动 XMind to Markdown 转换器...
%PYTHON_CMD% desktop_main.py

REM 如果程序异常退出，显示错误信息
if %errorlevel% neq 0 (
    echo 程序异常退出
    pause
)