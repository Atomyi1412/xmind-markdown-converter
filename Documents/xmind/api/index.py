#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vercel API 入口文件
"""

import sys
import os
from flask import Flask, request, send_from_directory, make_response

# 添加项目根目录到 Python 路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# 导入原始 Flask 应用
from web_app import app as original_app

# 创建新的 Flask 应用实例用于 Vercel（指定模板与静态目录，保持一致性）
app = Flask(
    __name__,
    template_folder=os.path.join(project_root, 'templates'),
    static_folder=os.path.join(project_root, 'static')
)
app.secret_key = original_app.secret_key
app.config.update(original_app.config)

# CORS: 允许跨域访问，支持预检
ALLOWED_ORIGINS = os.getenv('ALLOWED_ORIGINS', '*')  # 可在 Vercel 环境变量中设置精确白名单

@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = ALLOWED_ORIGINS
    response.headers['Access-Control-Allow-Methods'] = 'GET,POST,OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type,Authorization'
    response.headers['Access-Control-Allow-Credentials'] = 'true'
    return response

@app.route('/api/convert', methods=['OPTIONS'])
@app.route('/api/download', methods=['OPTIONS'])
@app.route('/convert', methods=['OPTIONS'])
@app.route('/download', methods=['OPTIONS'])
def handle_options():
    resp = make_response('', 204)
    return resp

# 导入原始应用的路由函数
from web_app import convert_file, download_file

# 健康检查端点，便于部署后验证
@app.route('/api/health', methods=['GET'])
def api_health():
    return {"status": "ok"}, 200

# API 路由 - 直接使用原始函数
@app.route('/convert', methods=['POST'])
@app.route('/api/convert', methods=['POST'])
def api_convert():
    return convert_file()

@app.route('/download', methods=['POST'])
@app.route('/api/download', methods=['POST'])
def api_download():
    return download_file()

# 导出 Flask 应用供 Vercel 使用
handler = app