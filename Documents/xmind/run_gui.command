#!/bin/bash
# XMind to Markdown 转换器 - GUI 启动脚本
# 双击此文件即可运行图形界面版本

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 切换到脚本目录
cd "$SCRIPT_DIR"

# 检查 Python 3 是否可用
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "错误: 未找到 Python 解释器"
    echo "请安装 Python 3"
    read -p "按任意键退出..."
    exit 1
fi

# 检查依赖是否已安装
echo "检查依赖..."
$PYTHON_CMD -c "import xmindparser, tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安装依赖..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "依赖安装失败，请手动运行: pip3 install -r requirements.txt"
        read -p "按任意键退出..."
        exit 1
    fi
fi

# 运行 GUI 程序
echo "启动 XMind to Markdown 转换器..."
$PYTHON_CMD desktop_main.py

# 如果程序异常退出，显示错误信息
if [ $? -ne 0 ]; then
    echo "程序异常退出"
    read -p "按任意键退出..."
fi