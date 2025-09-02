#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
XMind to Markdown 网页转换器
基于Flask的在线转换工具
"""

import os
import tempfile
from flask import Flask, request, render_template, send_file, flash, redirect, url_for, jsonify
from werkzeug.utils import secure_filename
from xmind_to_md import XMindToMarkdownConverter
from md_to_xmind import MarkdownToXMindConverter
# 新增：导入 md→md 工具模块
import sys
# 在可执行文件环境（如 PyInstaller）下，__file__ 不可靠，优先使用 _MEIPASS
BASE_DIR = getattr(sys, '_MEIPASS', os.path.dirname(__file__))
MD_TOOL_DIR = os.path.join(BASE_DIR, 'md_to_md_tool')
if MD_TOOL_DIR not in sys.path:
    sys.path.append(MD_TOOL_DIR)
try:
    import md_converter as md2md_module
except Exception as e:
    md2md_module = None
    print(f"md_to_md 模块导入失败: {e}")

app = Flask(__name__)
app.secret_key = 'xmind_converter_secret_key_2024'

# 配置
UPLOAD_FOLDER = tempfile.mkdtemp()
ALLOWED_EXTENSIONS = {'xmind', 'md'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

def allowed_file(filename):
    """检查文件扩展名是否允许"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_file():
    """处理文件转换"""
    try:
        # 检查是否有文件上传
        if 'file' not in request.files:
            return jsonify({'error': '没有选择文件'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': '没有选择文件'}), 400
        
        # 获取转换方向
        direction = request.form.get('direction', 'xmind_to_md')
        
        # 检查文件类型
        if file.filename is None:
            return jsonify({'error': '文件名无效'}), 400
        
        file_ext = file.filename.rsplit('.', 1)[1].lower() if '.' in file.filename else ''
        if direction == 'xmind_to_md' and file_ext != 'xmind':
            return jsonify({'error': '请选择 .xmind 文件'}), 400
        elif direction == 'md_to_xmind' and file_ext != 'md':
            return jsonify({'error': '请选择 .md 文件'}), 400
        elif direction == 'md_to_md' and file_ext != 'md':
            return jsonify({'error': '请选择 .md 文件'}), 400
        elif not allowed_file(file.filename):
            return jsonify({'error': '不支持的文件格式'}), 400
        
        # 获取转换格式（仅用于XMind到Markdown）
        format_type = request.form.get('format', 'header')
        
        # 保存上传的文件
        if file.filename is None:
            return jsonify({'error': '文件名无效'}), 400
        filename = secure_filename(file.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(input_path)
        
        # 根据转换方向执行不同的转换逻辑
        base_name = os.path.splitext(filename)[0]
        
        if direction == 'xmind_to_md':
            # XMind 到 Markdown
            if format_type == 'list':
                output_filename = f"{base_name}_list.md"
            else:
                output_filename = f"{base_name}.md"
            
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
            
            converter = XMindToMarkdownConverter()
            try:
                if format_type == 'list':
                    content = converter.convert_to_list_format(input_path, output_path)
                else:
                    content = converter.convert_file(input_path, output_path)
                success = True
            except Exception as e:
                print(f"XMind转换错误: {str(e)}")
                success = False
                content = ""
        
        elif direction == 'md_to_xmind':
            # Markdown 到 XMind
            output_filename = f"{base_name}.xmind"
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
            
            converter = MarkdownToXMindConverter()
            try:
                output_path = converter.convert_file(input_path, output_path)
                # 对于XMind文件，我们返回成功信息而不是文件内容
                content = f"成功转换为 XMind 文件: {output_filename}"
                success = True
            except Exception as e:
                print(f"Markdown转换错误: {str(e)}")
                success = False
                content = ""
        
        else:
            # Markdown 到 Markdown（为每个 ### 添加对应的 ##）
            output_filename = f"{base_name}（转换版）.md"
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
            try:
                if md2md_module is None:
                    raise Exception('md 转 md 模块不可用')
                converter = md2md_module.MarkdownConverter()
                if not converter.read_file(input_path):
                    raise Exception('读取 Markdown 文件失败')
                content = converter.convert() or ''
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                success = True
            except Exception as e:
                print(f"MD转换错误: {str(e)}")
                success = False
                content = ''
        
        if success:
            # 仅清理输入文件；输出文件在下载时使用
            try:
                os.remove(input_path)
            except:
                pass
            
            return jsonify({
                'success': True,
                'filename': output_filename,
                'content': content,
                'direction': direction
            })
        else:
            # 根据方向提供更准确的错误提示
            err_msg = '转换失败，请检查XMind文件格式' if direction == 'xmind_to_md' else '转换失败，请检查Markdown文件格式'
            return jsonify({'error': err_msg}), 500
        
    except Exception as e:
        return jsonify({'error': f'转换过程中出现错误: {str(e)}'}), 500

@app.route('/download', methods=['POST'])
def download_file():
    """下载转换后的文件"""
    try:
        if request.json is None:
            return jsonify({'error': '请求数据无效'}), 400
        content = request.json.get('content', '')
        filename = request.json.get('filename', 'converted.md')
        direction = request.json.get('direction', 'xmind_to_md')
        
        # Markdown -> XMind: 直接返回生成的 .xmind 二进制文件
        if direction == 'md_to_xmind' and filename.lower().endswith('.xmind'):
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            if not os.path.exists(file_path):
                return jsonify({'error': '文件不存在或已被清理'}), 404
            return send_file(
                file_path,
                as_attachment=True,
                download_name=filename,
                mimetype='application/vnd.xmind.workbook'
            )
        
        # 其它情况：按文本内容返回（用于 .md）
        temp_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        with open(temp_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return send_file(
            temp_path,
            as_attachment=True,
            download_name=filename,
            mimetype='text/markdown'
        )
        
    except Exception as e:
        return jsonify({'error': f'下载失败: {str(e)}'}), 500

# Vercel 部署处理函数
def handler(request):
    return app(request.environ, lambda status, headers: None)

if __name__ == '__main__':
    print("启动 XMind to Markdown 网页转换器...")
    print("访问地址: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)