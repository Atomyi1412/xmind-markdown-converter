#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vercel API 入口文件
"""

import sys
import os
from flask import Flask, request, send_from_directory

# 添加项目根目录到 Python 路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# 导入原始 Flask 应用
from web_app import app as original_app

# 创建新的 Flask 应用实例用于 Vercel
app = Flask(__name__)
app.secret_key = original_app.secret_key
app.config.update(original_app.config)

# 导入原始应用的路由函数
from web_app import convert_file, download_file

# API 路由 - 直接使用原始函数
@app.route('/convert', methods=['POST'])
def api_convert():
    return convert_file()

@app.route('/download', methods=['POST'])
def api_download():
    return download_file()

# 导出 Flask 应用供 Vercel 使用
handler = app