#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化版GUI测试 - 专门解决macOS显示问题
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

class SimpleTestGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("XMind转换器 - 简化测试版")
        self.root.geometry("700x400")
        self.root.configure(bg="white")
        
        # 变量
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        
        self.create_widgets()
        
    def create_widgets(self):
        # 大标题
        title = tk.Label(self.root, text="XMind to Markdown 转换器", 
                        font=("Arial", 20, "bold"), bg="white", fg="black")
        title.pack(pady=20)
        
        # 状态显示区域 - 使用最大字体和高对比度
        status_frame = tk.Frame(self.root, bg="#000080", relief=tk.RAISED, bd=3)
        status_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # 选中文件显示 - 超大字体
        self.file_status = tk.Label(status_frame, 
                                   text="📁 未选择文件",
                                   font=("Arial", 18, "bold"),
                                   fg="white", bg="#000080",
                                   pady=10)
        self.file_status.pack(fill=tk.X)
        
        # 输出预览显示 - 超大字体
        self.output_status = tk.Label(status_frame,
                                     text="💾 输出: 未设置", 
                                     font=("Arial", 16, "bold"),
                                     fg="yellow", bg="#000080",
                                     pady=5)
        self.output_status.pack(fill=tk.X)
        
        # 文件选择按钮 - 超大按钮
        select_btn = tk.Button(self.root, text="选择 XMind 文件",
                              font=("Arial", 16, "bold"),
                              bg="#00AA00", fg="white",
                              command=self.select_file,
                              pady=15, padx=30)
        select_btn.pack(pady=30)
        
        # 输入框显示 - 大字体
        input_frame = tk.Frame(self.root, bg="white")
        input_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(input_frame, text="选中的文件:", font=("Arial", 14, "bold"), bg="white").pack(anchor=tk.W)
        self.input_display = tk.Entry(input_frame, textvariable=self.input_file, 
                                     font=("Arial", 12), state="readonly",
                                     bg="#F0F0F0", fg="black")
        self.input_display.pack(fill=tk.X, pady=5)
        
        # 输出框显示 - 大字体
        output_frame = tk.Frame(self.root, bg="white")
        output_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(output_frame, text="输出文件:", font=("Arial", 14, "bold"), bg="white").pack(anchor=tk.W)
        self.output_display = tk.Entry(output_frame, textvariable=self.output_file,
                                      font=("Arial", 12), state="readonly",
                                      bg="#F0F0F0", fg="black")
        self.output_display.pack(fill=tk.X, pady=5)
        
        # 测试按钮
        test_btn = tk.Button(self.root, text="测试显示更新",
                            font=("Arial", 14),
                            bg="#FF6600", fg="white",
                            command=self.test_update,
                            pady=10)
        test_btn.pack(pady=20)
        
    def select_file(self):
        filename = filedialog.askopenfilename(
            title="选择 XMind 文件",
            filetypes=[("XMind 文件", "*.xmind"), ("所有文件", "*.*")]
        )
        if filename:
            print(f"[DEBUG] 选择文件: {filename}")
            self.input_file.set(filename)
            
            # 更新状态显示
            file_name = os.path.basename(filename)
            self.file_status.config(text=f"📁 已选择: {file_name}")
            
            # 生成输出文件名
            base_name = Path(filename).stem
            output_dir = Path(filename).parent
            output_path = output_dir / f"{base_name}.md"
            
            self.output_file.set(str(output_path))
            self.output_status.config(text=f"💾 输出: {base_name}.md")
            
            # 强制刷新
            self.root.update_idletasks()
            self.root.update()
            
            print(f"[DEBUG] 界面更新完成")
            print(f"[DEBUG] 文件状态: {self.file_status.cget('text')}")
            print(f"[DEBUG] 输出状态: {self.output_status.cget('text')}")
            
    def test_update(self):
        """测试界面更新"""
        import time
        self.file_status.config(text="📁 测试文件显示", bg="#FF0000")
        self.output_status.config(text="💾 测试输出显示", bg="#FF0000")
        self.root.update_idletasks()
        self.root.update()
        print("[DEBUG] 测试更新完成")
        
        # 2秒后恢复
        self.root.after(2000, self.restore_display)
        
    def restore_display(self):
        self.file_status.config(bg="#000080")
        self.output_status.config(bg="#000080")
        if not self.input_file.get():
            self.file_status.config(text="📁 未选择文件")
            self.output_status.config(text="💾 输出: 未设置")

def main():
    root = tk.Tk()
    app = SimpleTestGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()