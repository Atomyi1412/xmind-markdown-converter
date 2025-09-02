#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Desktop launcher for XMind ⇄ Markdown Converter.
- Starts the embedded Flask server on a free localhost port
- Opens a native desktop window via pywebview (fallback to system browser)
"""
import os
import sys
import threading
import time
import socket
import webbrowser

# Ensure local imports work whether running source or PyInstaller bundle
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from web_app import app  # reuse the existing Flask app and templates


def find_free_port(preferred=5000):
    # Try preferred first, else ask OS for a free one
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind(('127.0.0.1', preferred))
            return preferred
        except OSError:
            pass
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def run_server(port: int):
    # Disable reloader for threaded run
    app.run(host='127.0.0.1', port=port, debug=False, use_reloader=False)


def wait_for_server(url: str, timeout: float = 10.0):
    import urllib.request
    start = time.time()
    while time.time() - start < timeout:
        try:
            with urllib.request.urlopen(url, timeout=1) as resp:
                if resp.status in (200, 302, 404):
                    return True
        except Exception:
            time.sleep(0.2)
    return False


def open_desktop(url: str):
    try:
        import webview  # pywebview
        window = webview.create_window('XMind ⇄ Markdown 转换器', url,
                                       width=1100, height=800, resizable=True)
        webview.start()
    except Exception:
        # Fallback to default browser
        webbrowser.open_new(url)
        # Keep main thread alive while Flask server runs
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    port = find_free_port(5000)
    url = f'http://127.0.0.1:{port}/'

    t = threading.Thread(target=run_server, args=(port,), daemon=True)
    t.start()

    # Wait for server to be reachable, then open desktop UI
    if wait_for_server(url, timeout=15.0):
        open_desktop(url)
    else:
        print('服务器启动超时，请稍后在浏览器中访问: ', url)
        webbrowser.open_new(url)
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass