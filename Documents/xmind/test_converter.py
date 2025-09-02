#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 XMind to Markdown 转换器

这个脚本用于测试转换器的功能，并提供使用示例。
"""

import os
import sys
from xmind_to_md import XMindToMarkdownConverter

def test_converter_with_sample_data():
    """
    使用示例数据测试转换器
    """
    print("=== XMind to Markdown 转换器测试 ===")
    print()
    
    # 模拟 XMind 数据结构
    sample_data = [
        {
            "topic": {
                "title": "项目管理",
                "note": "这是一个关于项目管理的思维导图",
                "topics": [
                    {
                        "title": "项目规划",
                        "topics": [
                            {
                                "title": "需求分析",
                                "note": "收集和分析用户需求"
                            },
                            {
                                "title": "时间安排",
                                "topics": [
                                    {"title": "里程碑设定"},
                                    {"title": "任务分解"}
                                ]
                            }
                        ]
                    },
                    {
                        "title": "团队管理",
                        "topics": [
                            {"title": "人员分工"},
                            {"title": "沟通协调"},
                            {"title": "绩效评估"}
                        ]
                    },
                    {
                        "title": "风险控制",
                        "note": "识别和管理项目风险",
                        "topics": [
                            {"title": "风险识别"},
                            {"title": "风险评估"},
                            {"title": "应对策略"}
                        ]
                    }
                ]
            }
        }
    ]
    
    # 创建转换器实例
    converter = XMindToMarkdownConverter()
    
    # 测试标题格式转换
    print("1. 测试标题格式转换:")
    print("-" * 40)
    
    converter.output_lines = []
    converter._convert_content(sample_data)
    header_format = '\n'.join(converter.output_lines)
    
    print(header_format)
    print()
    
    # 保存标题格式示例
    with open('example_header_format.md', 'w', encoding='utf-8') as f:
        f.write(header_format)
    print("✅ 标题格式示例已保存到: example_header_format.md")
    print()
    
    # 测试列表格式转换
    print("2. 测试列表格式转换:")
    print("-" * 40)
    
    converter.output_lines = []
    for sheet in sample_data:
        if 'topic' in sheet:
            converter._convert_topic_to_list(sheet['topic'], level=0)
    
    list_format = '\n'.join(converter.output_lines)
    print(list_format)
    print()
    
    # 保存列表格式示例
    with open('example_list_format.md', 'w', encoding='utf-8') as f:
        f.write(list_format)
    print("✅ 列表格式示例已保存到: example_list_format.md")
    print()

def show_usage_examples():
    """
    显示使用示例
    """
    print("=== 使用示例 ===")
    print()
    print("1. 安装依赖:")
    print("   pip install -r requirements.txt")
    print()
    print("2. 基本使用:")
    print("   python xmind_to_md.py your_file.xmind")
    print()
    print("3. 指定输出文件:")
    print("   python xmind_to_md.py your_file.xmind -o output.md")
    print()
    print("4. 使用列表格式:")
    print("   python xmind_to_md.py your_file.xmind --list")
    print()
    print("5. 查看帮助:")
    print("   python xmind_to_md.py --help")
    print()

def check_dependencies():
    """
    检查依赖是否已安装
    """
    print("=== 依赖检查 ===")
    print()
    
    try:
        import xmindparser
        print("✅ xmindparser 已安装")
    except ImportError:
        print("❌ xmindparser 未安装")
        print("   请运行: pip install xmindparser")
        return False
    
    print()
    return True

def main():
    """
    主测试函数
    """
    print("XMind to Markdown 转换器 - 测试脚本")
    print("=" * 50)
    print()
    
    # 检查依赖
    if not check_dependencies():
        print("请先安装依赖库后再运行测试")
        return
    
    # 显示使用示例
    show_usage_examples()
    
    # 运行功能测试
    test_converter_with_sample_data()
    
    print("=== 测试完成 ===")
    print()
    print("现在你可以:")
    print("1. 查看生成的示例文件: example_header_format.md 和 example_list_format.md")
    print("2. 准备你的 XMind 文件并使用转换器")
    print("3. 运行: python xmind_to_md.py your_file.xmind")
    print()

if __name__ == '__main__':
    main()