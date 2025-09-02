#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Netlify Function for file download
"""

import json
import base64
from urllib.parse import parse_qs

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
        
        # Parse request body
        body = event.get('body', '')
        if event.get('isBase64Encoded'):
            body = base64.b64decode(body).decode('utf-8')
        
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            return {
                'statusCode': 400,
                'headers': {'Access-Control-Allow-Origin': '*'},
                'body': json.dumps({'error': 'Invalid JSON'})
            }
        
        content = data.get('content')
        filename = data.get('filename')
        is_binary = data.get('is_binary', False)
        
        if not content or not filename:
            return {
                'statusCode': 400,
                'headers': {'Access-Control-Allow-Origin': '*'},
                'body': json.dumps({'error': 'Missing content or filename'})
            }
        
        # Prepare response headers
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Content-Disposition': f'attachment; filename="{filename}"'
        }
        
        if is_binary:
            # For binary files (XMind), content is already base64 encoded
            headers['Content-Type'] = 'application/octet-stream'
            return {
                'statusCode': 200,
                'headers': headers,
                'body': content,
                'isBase64Encoded': True
            }
        else:
            # For text files (Markdown)
            headers['Content-Type'] = 'text/markdown; charset=utf-8'
            return {
                'statusCode': 200,
                'headers': headers,
                'body': content
            }
    
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': str(e)})
        }