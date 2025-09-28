#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
编码测试脚本
Encoding Test Script

测试中文字符显示是否正常
"""

import sys
import os
from pathlib import Path

# 设置 UTF-8 编码
if sys.platform.startswith('win'):
    # Windows 系统编码设置
    import locale
    try:
        # 尝试设置控制台编码为 UTF-8
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.detach())
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.detach())
    except Exception:
        pass

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_encoding():
    """测试编码"""
    print("=" * 50)
    print("编码测试")
    print("=" * 50)
    
    # 测试中文字符
    test_strings = [
        "水印处理本地应用",
        "文本水印",
        "透明度",
        "位置选择",
        "导出图片",
        "Microsoft YaHei 字体测试"
    ]
    
    print("中文字符测试:")
    for i, text in enumerate(test_strings, 1):
        print(f"{i}. {text}")
    
    # 测试 tkinter 字体
    try:
        import tkinter as tk
        import tkinter.font as tkFont
        
        root = tk.Tk()
        root.withdraw()  # 隐藏窗口
        
        # 获取字体列表
        fonts = list(tkFont.families())
        
        print(f"\n系统字体数量: {len(fonts)}")
        
        # 查找中文字体
        chinese_fonts = []
        for font in fonts:
            if any(keyword in font.lower() for keyword in ['microsoft', 'yahei', 'simsun', 'simhei']):
                chinese_fonts.append(font)
        
        print(f"中文字体: {chinese_fonts[:5]}")  # 显示前5个
        
        root.destroy()
        
    except Exception as e:
        print(f"字体测试失败: {e}")
    
    print("\n编码测试完成")
    print("=" * 50)

if __name__ == "__main__":
    test_encoding()
