#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Netlify Function for file conversion
"""

import json
import sys
import os
import tempfile
from urllib.parse import parse_qs
import base64

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, project_root)

# Import conversion modules
try:
    import xmind_to_md
    import md_to_xmind
    from md_converter import MarkdownConverter
except ImportError as e:
    print(f"Import error: {e}")

def handler(event, context):
    try:
        # Handle CORS preflight
        if event.get('httpMethod') == 'OPTIONS':
            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Headers': 'Content-Type',
                    'Access-Control-Allow-Methods': 'POST, OPTIONS'
                },
                'body': ''
            }
        
        if event.get('httpMethod') != 'POST':
            return {
                'statusCode': 405,
                'headers': {'Access-Control-Allow-Origin': '*'},
                'body': json.dumps({'error': 'Method not allowed'})
            }
        
        # Parse form data
        body = event.get('body', '')
        if event.get('isBase64Encoded'):
            body = base64.b64decode(body).decode('utf-8')
        
        # Parse multipart form data (simplified)
        lines = body.split('\n')
        direction = None
        file_content = None
        filename = None
        
        for i, line in enumerate(lines):
            if 'name="direction"' in line:
                direction = lines[i + 2].strip()
            elif 'name="file"' in line:
                # Find filename
                if 'filename=' in line:
                    filename = line.split('filename=')[1].strip('"')
                # Find file content (skip headers)
                content_start = i + 1
                while content_start < len(lines) and lines[content_start].strip():
                    content_start += 1
                content_start += 1
                
                # Find content end
                content_end = content_start
                while content_end < len(lines) and not lines[content_end].startswith('--'):
                    content_end += 1
                
                file_content = '\n'.join(lines[content_start:content_end])
                break
        
        if not direction or not file_content or not filename:
            return {
                'statusCode': 400,
                'headers': {'Access-Control-Allow-Origin': '*'},
                'body': json.dumps({'error': 'Missing required fields'})
            }
        
        # Create temporary files
        with tempfile.NamedTemporaryFile(mode='w+b', delete=False, suffix=os.path.splitext(filename)[1]) as temp_input:
            temp_input.write(file_content.encode('utf-8'))
            temp_input_path = temp_input.name
        
        try:
            if direction == 'xmind_to_md':
                # Convert XMind to Markdown
                md_content = xmind_to_md.xmind_to_markdown(temp_input_path)
                return {
                    'statusCode': 200,
                    'headers': {'Access-Control-Allow-Origin': '*'},
                    'body': json.dumps({
                        'success': True,
                        'content': md_content,
                        'filename': os.path.splitext(filename)[0] + '.md'
                    })
                }
            
            elif direction == 'md_to_xmind':
                # Convert Markdown to XMind
                output_path = temp_input_path.replace('.md', '.xmind')
                md_to_xmind.markdown_to_xmind(temp_input_path, output_path)
                
                with open(output_path, 'rb') as f:
                    xmind_content = base64.b64encode(f.read()).decode('utf-8')
                
                return {
                    'statusCode': 200,
                    'headers': {'Access-Control-Allow-Origin': '*'},
                    'body': json.dumps({
                        'success': True,
                        'content': xmind_content,
                        'filename': os.path.splitext(filename)[0] + '.xmind',
                        'is_binary': True
                    })
                }
            
            elif direction == 'md_to_md':
                # Convert Markdown to Markdown (add secondary headers)
                converter = MarkdownConverter()
                content = converter.read_file(temp_input_path)
                converted_content = converter.convert(content)
                
                return {
                    'statusCode': 200,
                    'headers': {'Access-Control-Allow-Origin': '*'},
                    'body': json.dumps({
                        'success': True,
                        'content': converted_content,
                        'filename': os.path.splitext(filename)[0] + '_converted.md'
                    })
                }
            
            else:
                return {
                    'statusCode': 400,
                    'headers': {'Access-Control-Allow-Origin': '*'},
                    'body': json.dumps({'error': 'Invalid conversion direction'})
                }
        
        finally:
            # Clean up temporary files
            if os.path.exists(temp_input_path):
                os.unlink(temp_input_path)
    
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': str(e)})
        }