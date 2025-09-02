#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
XMind to Markdown Converter - GUI Version (Pack Layout)

图形界面版本的 XMind 到 Markdown 转换工具
使用 pack 布局以提高兼容性
"""

import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
from pathlib import Path

print("正在导入模块...")

# 导入转换器
try:
    from xmind_to_md import XMindToMarkdownConverter
    print("转换器模块导入成功")
except ImportError:
    print("错误：无法导入转换器模块")
    messagebox.showerror("错误", "无法导入转换器模块，请确保 xmind_to_md.py 文件存在")
    sys.exit(1)

try:
    import xmindparser
    print("xmindparser 模块导入成功")
except ImportError:
    print("错误：xmindparser 模块未安装")
    messagebox.showerror("依赖缺失", "请先安装 xmindparser 库\n运行: pip install xmindparser")
    sys.exit(1)


class XMindConverterGUI:
    """XMind 转换器图形界面"""
    
    def __init__(self, root):
        print("初始化 GUI...")
        self.root = root
        self.root.title("XMind to Markdown 转换器")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # 变量
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.format_choice = tk.StringVar(value="header")
        self.auto_output = tk.BooleanVar(value=True)
        
        # 监听输入文件路径变化（无论是浏览选择还是手动输入）
        self.input_file.trace_add("write", self.on_input_file_changed)
        
        print("创建界面组件...")
        # 创建界面
        self.create_widgets()
        
        # 转换器实例
        self.converter = XMindToMarkdownConverter()
        print("GUI 初始化完成")

    def create_widgets(self):
        """创建界面组件"""
        # 主容器
        main_container = tk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # 标题
        title_label = tk.Label(main_container, text="XMind to Markdown 转换器", 
                              font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 10))
        print("标题创建完成")
        
        # 状态信息区域（顶部显示选中文件和输出预览）- 使用超高对比度
        status_frame = tk.Frame(main_container, bg="#000080", relief=tk.RAISED, bd=3)
        status_frame.pack(fill=tk.X, pady=(0, 15))
        
        # 选中文件显示（超大字体，超高对比度）
        self.selected_file_display = tk.Label(
            status_frame,
            text="📁 未选择文件",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#000080",
            anchor="w",
            padx=15,
            pady=10
        )
        self.selected_file_display.pack(fill=tk.X)
        
        # 输出预览显示（超大字体，超高对比度）
        self.output_preview_display = tk.Label(
            status_frame,
            text="💾 输出预览: 未设置",
            font=("Arial", 16, "bold"),
            fg="yellow",
            bg="#000080",
            anchor="w",
            padx=15,
            pady=8
        )
        self.output_preview_display.pack(fill=tk.X)
        print("状态信息区域创建完成")
        
        # 输入文件选择区域（简化布局）
        tk.Label(main_container, text="选择 XMind 文件:", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        input_frame = tk.Frame(main_container)
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 简化的输入框和按钮布局
        self.input_entry = tk.Entry(input_frame, textvariable=self.input_file, font=("Arial", 11), bd=2, relief=tk.SUNKEN)
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        tk.Button(input_frame, text="浏览", command=self.browse_input_file, font=("Arial", 11), padx=20).pack(side=tk.RIGHT)
        
        print("输入文件选择区域创建完成")
        
        # 输出格式选择区域（简化布局）
        tk.Label(main_container, text="输出格式:", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        format_frame = tk.Frame(main_container)
        format_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Radiobutton(format_frame, text="标题格式 (# ## ###)", font=("Arial", 11),
                      variable=self.format_choice, value="header", command=self.on_format_change).pack(side=tk.LEFT)
        tk.Radiobutton(format_frame, text="列表格式 (- - -)", font=("Arial", 11),
                      variable=self.format_choice, value="list", command=self.on_format_change).pack(side=tk.LEFT, padx=(30, 0))
        print("输出格式选择区域创建完成")
        
        # 输出文件设置区域（简化布局）
        tk.Label(main_container, text="输出文件:", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        tk.Checkbutton(main_container, text="自动生成输出文件名", font=("Arial", 11),
                      variable=self.auto_output, command=self.toggle_output_entry).pack(anchor=tk.W, pady=(0, 5))
        
        output_frame = tk.Frame(main_container)
        output_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 简化的输出文件选择布局
        self.output_entry = tk.Entry(output_frame, textvariable=self.output_file, font=("Arial", 11), bd=2, relief=tk.SUNKEN)
        self.output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        self.output_button = tk.Button(output_frame, text="浏览", command=self.browse_output_file, font=("Arial", 11), padx=20, state="disabled")
        self.output_button.pack(side=tk.RIGHT)
        
        # 保留小预览标签
        self.output_preview_label = tk.Label(
            main_container,
            text="",
            fg="#666666",
            font=("Arial", 9),
            anchor="w"
        )
        self.output_preview_label.pack(anchor=tk.W, pady=(2, 0))
        print("输出文件设置区域创建完成")
        
        # 按钮区域
        button_frame = tk.Frame(main_container)
        button_frame.pack(pady=20)
        
        self.convert_button = tk.Button(button_frame, text="开始转换", command=self.start_conversion)
        self.convert_button.pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(button_frame, text="清空", command=self.clear_all).pack(side=tk.LEFT)
        print("按钮区域创建完成")
        
        # 进度条
        self.progress = ttk.Progressbar(main_container, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=10)
        
        # 状态标签
        self.status_label = tk.Label(main_container, text="准备就绪", fg="green")
        self.status_label.pack(pady=5)
        print("进度条和状态标签创建完成")
        
        # 结果文本框区域
        result_frame = tk.LabelFrame(main_container, text="转换结果")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # 文本框和滚动条
        text_frame = tk.Frame(result_frame)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.result_text = tk.Text(text_frame, height=10, wrap=tk.WORD)
        scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)
        
        self.result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        print("结果文本框区域创建完成")
        
        # 底部按钮
        bottom_frame = tk.Frame(main_container)
        bottom_frame.pack(pady=10)
        
        tk.Button(bottom_frame, text="打开输出文件夹", command=self.open_output_folder).pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(bottom_frame, text="关于", command=self.show_about).pack(side=tk.LEFT)
        print("底部按钮创建完成")
        
        # 初始时，根据勾选状态设置输出输入框与预览
        self.toggle_output_entry()
        
        print("所有界面组件创建完成")

    def browse_input_file(self):
        """浏览输入文件"""
        filename = filedialog.askopenfilename(
            title="选择 XMind 文件",
            filetypes=[("XMind 文件", "*.xmind"), ("所有文件", "*.*")]
        )
        if filename:
            self.input_file.set(filename)
            # on_input_file_changed 会负责更新标签和输出预览

    def browse_output_file(self):
        """浏览输出文件"""
        filename = filedialog.asksaveasfilename(
            title="保存 Markdown 文件",
            defaultextension=".md",
            filetypes=[("Markdown 文件", "*.md"), ("所有文件", "*.*")]
        )
        if filename:
            self._set_output_value(filename)
            # 同步更新顶部显示和小预览
            self.output_preview_display.config(text=f"💾 输出预览: {filename}")
            self.output_preview_label.config(text=f"输出: {os.path.basename(filename)}")
            self.root.update_idletasks()
            print(f"[DEBUG] 手动选择输出文件: {filename}")

    def toggle_output_entry(self):
        """切换输出文件输入框状态"""
        if self.auto_output.get():
            self.output_entry.config(state="disabled")
            self.output_button.config(state="disabled")
            self.generate_output_filename()
            print("[DEBUG] 切换到自动生成输出文件名模式")
        else:
            self.output_entry.config(state="normal")
            self.output_button.config(state="normal")
            # 手动模式显示当前值
            current = self.output_file.get()
            if current:
                self.output_preview_display.config(text=f"💾 输出预览: {current}")
                self.output_preview_label.config(text=f"输出: {os.path.basename(current)}")
            else:
                self.output_preview_display.config(text="💾 输出预览: 未设置")
                self.output_preview_label.config(text="")
            self.root.update_idletasks()
            print("[DEBUG] 切换到手动选择输出文件名模式")

    def on_format_change(self):
        """格式选择改变时的处理"""
        if self.auto_output.get() and self.input_file.get():
            self.generate_output_filename()

    def generate_output_filename(self):
        """自动生成输出文件名"""
        input_path = self.input_file.get()
        if input_path:
            base_name = Path(input_path).stem
            output_dir = Path(input_path).parent
            
            if self.format_choice.get() == "list":
                output_filename = f"{base_name}_list.md"
            else:
                output_filename = f"{base_name}.md"
            
            output_path = output_dir / output_filename
            print(f"[DEBUG] 自动生成输出文件名: {output_path}")
            self._set_output_value(str(output_path))
            # 同步更新顶部显示、小预览和状态栏
            self.output_preview_display.config(text=f"💾 输出: {output_filename}")
            self.output_preview_label.config(text=f"输出: {output_filename}")
            self.status_label.config(text=f"已选择文件，输出预览: {output_filename}", fg="blue")
            # 强制刷新界面
            self.root.update_idletasks()
            self.root.update()
            print(f"[DEBUG] 输出预览更新完成: {output_filename}")
        else:
            self.output_preview_display.config(text="💾 输出预览: 未设置")
            self.output_preview_label.config(text="")
            self.root.update_idletasks()
            self.root.update()

    def on_input_file_changed(self, *args):
        """当输入文件路径发生变化时，更新选中文件名显示与输出预览"""
        path = self.input_file.get()
        print(f"[DEBUG] 选中文件路径更新: {path}")
        if path:
            file_name = os.path.basename(path)
            # 更新顶部状态显示
            self.selected_file_display.config(text=f"📁 已选择: {file_name}")
            # 更新窗口标题
            self.root.title(f"XMind to Markdown 转换器 - {file_name}")
            self.status_label.config(text=f"已选择: {file_name}", fg="blue")
            if self.auto_output.get():
                self.generate_output_filename()
            # 强制刷新界面
            self.root.update_idletasks()
            self.root.update()
            print(f"[DEBUG] 界面更新完成 - 文件名: {file_name}")
        else:
            self.selected_file_display.config(text="📁 未选择文件")
            self.root.title("XMind to Markdown 转换器")
            self.status_label.config(text="准备就绪", fg="green")
            self.root.update_idletasks()
            self.root.update()

    # --- 工具方法 ---
    def _set_output_value(self, value: str):
        """在保持 UI 正常的前提下，安全地更新输出 Entry 与变量"""
        # 先更新变量
        self.output_file.set(value)
        # 若 Entry 处于禁用，为了确保 macOS Aqua 下能即时显示，临时启用再还原
        state = str(self.output_entry.cget("state"))
        if state == "disabled":
            self.output_entry.config(state="normal")
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, value)
            self.output_entry.config(state="disabled")
        else:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, value)
        self.root.update_idletasks()

    def clear_all(self):
        """清空所有输入"""
        self.input_file.set("")
        self.output_file.set("")
        # 重置顶部显示
        self.selected_file_display.config(text="📁 未选择文件")
        self.output_preview_display.config(text="💾 输出预览: 未设置")
        # 重置小预览
        self.output_preview_label.config(text="")
        # 重置窗口标题
        self.root.title("XMind to Markdown 转换器")
        self.result_text.delete(1.0, tk.END)
        self.status_label.config(text="准备就绪", fg="green")
        print("[DEBUG] 界面已清空")
    
    def start_conversion(self):
        """开始转换（在新线程中）"""
        if not self.input_file.get():
            messagebox.showerror("错误", "请选择输入文件")
            return
        
        if not self.auto_output.get() and not self.output_file.get():
            messagebox.showerror("错误", "请指定输出文件")
            return
        
        # 禁用转换按钮
        self.convert_button.config(state="disabled")
        self.progress.start()
        self.status_label.config(text="正在转换...", fg="blue")
        
        # 在新线程中执行转换
        thread = threading.Thread(target=self.perform_conversion)
        thread.daemon = True
        thread.start()
    
    def perform_conversion(self):
        """执行转换"""
        try:
            input_path = self.input_file.get()
            
            # 生成输出文件名（如果需要）
            if self.auto_output.get():
                self.generate_output_filename()
            
            output_path = self.output_file.get()
            
            # 执行转换
            if self.format_choice.get() == "list":
                content = self.converter.convert_to_list_format(input_path, output_path)
            else:
                content = self.converter.convert_file(input_path, output_path)
            
            # 更新界面（在主线程中）
            self.root.after(0, self.conversion_success, content, output_path)
            
        except Exception as e:
            # 更新界面（在主线程中）
            self.root.after(0, self.conversion_error, str(e))
    
    def conversion_success(self, content, output_path):
        """转换成功"""
        self.progress.stop()
        self.convert_button.config(state="normal")
        self.status_label.config(text=f"转换完成: {output_path}", fg="green")
        
        # 显示转换结果
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, content)
        
        messagebox.showinfo("成功", f"转换完成！\n输出文件: {output_path}")
    
    def conversion_error(self, error_msg):
        """转换失败"""
        self.progress.stop()
        self.convert_button.config(state="normal")
        self.status_label.config(text=f"转换失败: {error_msg}", fg="red")
        
        messagebox.showerror("错误", f"转换失败:\n{error_msg}")
    
    def open_output_folder(self):
        """打开输出文件夹"""
        output_path = self.output_file.get()
        if output_path and os.path.exists(output_path):
            folder_path = os.path.dirname(output_path)
            if sys.platform == "darwin":  # macOS
                os.system(f"open '{folder_path}'")
            elif sys.platform == "win32":  # Windows
                os.system(f"explorer '{folder_path}'")
            else:  # Linux
                os.system(f"xdg-open '{folder_path}'")
        else:
            messagebox.showwarning("警告", "输出文件不存在")
    
    def show_about(self):
        """显示关于信息"""
        about_text = """
XMind to Markdown 转换器 v1.1

功能特性:
• 支持 XMind 文件转换为 Markdown
• 两种输出格式：标题格式和列表格式
• 保留思维导图层级结构
• 支持备注内容转换
• 图形界面，操作简单

开发者: AI Assistant
许可证: MIT License
        """
        messagebox.showinfo("关于", about_text)


def main():
    """主函数"""
    print("启动 XMind to Markdown 转换器...")
    
    # 创建主窗口
    root = tk.Tk()
    print("主窗口创建完成")
    
    # 设置主题（如果支持）
    try:
        style = ttk.Style()
        available_themes = style.theme_names()
        print(f"可用主题: {available_themes}")
        
        if sys.platform == "darwin" and "aqua" in available_themes:
            style.theme_use("aqua")
            print("使用 aqua 主题")
        elif "clam" in available_themes:
            style.theme_use("clam")
            print("使用 clam 主题")
        elif "alt" in available_themes:
            style.theme_use("alt")
            print("使用 alt 主题")
        else:
            style.theme_use(available_themes[0])
            print(f"使用默认主题: {available_themes[0]}")
    except Exception as e:
        print(f"主题设置失败: {e}")
    
    # 创建应用
    app = XMindConverterGUI(root)
    
    # 预先刷新一次布局
    try:
        root.update_idletasks()
        print("布局刷新完成")
    except Exception as e:
        print(f"布局刷新失败: {e}")
    
    print("启动主循环")
    # 运行主循环
    root.mainloop()
    
    print("程序结束")


if __name__ == "__main__":
    main()