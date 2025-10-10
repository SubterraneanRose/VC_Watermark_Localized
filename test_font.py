#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体测试脚本
Font Test Script

测试字体加载和水印渲染
"""

import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.core.watermark_engine import WatermarkEngine
from PIL import Image, ImageDraw, ImageFont
import tempfile
import os

def test_font_loading():
    """测试字体加载"""
    print("=" * 50)
    print("字体加载测试")
    print("=" * 50)
    
    engine = WatermarkEngine()
    
    # 测试字体获取
    fonts_to_test = [
        "Arial",
        "Microsoft YaHei", 
        "SimHei",
        "DejaVu Sans",
        "default"
    ]
    
    for font_name in fonts_to_test:
        try:
            font = engine.get_font(font_name, 24)
            if font:
                print(f"✅ {font_name}: 加载成功")
            else:
                print(f"❌ {font_name}: 加载失败")
        except Exception as e:
            print(f"❌ {font_name}: 异常 - {e}")

def test_watermark_rendering():
    """测试水印渲染"""
    print("\n" + "=" * 50)
    print("水印渲染测试")
    print("=" * 50)
    
    try:
        # 创建测试图片
        test_image = Image.new('RGB', (400, 300), color='lightblue')
        
        engine = WatermarkEngine()
        
        # 测试中文水印
        watermarked = engine.apply_text_watermark(
            test_image,
            text="水印测试",
            position="右下",
            opacity=0.8
        )
        
        # 保存测试图片
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            output_path = tmp_file.name
        
        watermarked.save(output_path, 'PNG')
        print(f"✅ 水印渲染成功，保存到: {output_path}")
        
        # 清理临时文件
        os.unlink(output_path)
        
        return True
        
    except Exception as e:
        print(f"❌ 水印渲染失败: {e}")
        return False

def test_gui_fonts():
    """测试 GUI 字体"""
    print("\n" + "=" * 50)
    print("GUI 字体测试")
    print("=" * 50)
    
    try:
        import tkinter as tk
        import tkinter.font as tkFont
        
        root = tk.Tk()
        root.withdraw()  # 隐藏窗口
        
        # 获取可用字体
        fonts = list(tkFont.families())
        print(f"系统字体总数: {len(fonts)}")
        
        # 显示前10个字体
        print("前10个字体:")
        for i, font in enumerate(fonts[:10], 1):
            print(f"  {i}. {font}")
        
        # 测试字体渲染
        test_fonts = ["Arial", "Times", "Courier"]
        for font_name in test_fonts:
            try:
                if font_name in fonts:
                    font = tkFont.Font(family=font_name, size=12)
                    print(f"✅ {font_name}: 可用")
                else:
                    print(f"❌ {font_name}: 不可用")
            except Exception as e:
                print(f"❌ {font_name}: 错误 - {e}")
        
        root.destroy()
        
    except Exception as e:
        print(f"❌ GUI 字体测试失败: {e}")

def main():
    """主测试函数"""
    print("字体和水印功能测试")
    print(f"Python 版本: {sys.version}")
    print(f"平台: {sys.platform}")
    
    test_font_loading()
    test_gui_fonts()
    success = test_watermark_rendering()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 字体测试完成，水印功能正常！")
    else:
        print("⚠️ 字体测试完成，但水印功能可能有问题")
    print("=" * 50)
    
    return success

if __name__ == "__main__":
    main()


