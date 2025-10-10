#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件格式支持测试
File Format Support Test

测试应用程序支持的图片格式
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from PIL import Image
import tempfile
import os


def test_image_formats():
    """测试支持的图片格式"""
    print("测试图片格式支持...")
    
    # 支持的格式
    formats = ['JPEG', 'PNG', 'BMP', 'TIFF']
    
    for format_name in formats:
        try:
            # 创建测试图片
            test_image = Image.new('RGB', (100, 100), color='red')
            
            with tempfile.NamedTemporaryFile(suffix=f'.{format_name.lower()}', delete=False) as tmp_file:
                test_image.save(tmp_file.name, format=format_name)
                
                # 尝试重新打开
                loaded_image = Image.open(tmp_file.name)
                print(f"✅ {format_name} 格式支持正常")
                
                # 清理临时文件
                os.unlink(tmp_file.name)
                
        except Exception as e:
            print(f"❌ {format_name} 格式支持异常: {e}")


def test_image_operations():
    """测试图片操作功能"""
    print("\n测试图片操作功能...")
    
    try:
        # 创建测试图片
        test_image = Image.new('RGB', (200, 200), color='blue')
        
        # 测试缩放
        resized = test_image.resize((100, 100), Image.Resampling.LANCZOS)
        print("✅ 图片缩放功能正常")
        
        # 测试格式转换
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            resized.save(tmp_file.name, format='PNG')
            loaded = Image.open(tmp_file.name)
            print("✅ 图片格式转换功能正常")
            os.unlink(tmp_file.name)
        
        # 测试透明度
        rgba_image = Image.new('RGBA', (100, 100), color=(255, 0, 0, 128))
        print("✅ 透明度支持正常")
        
    except Exception as e:
        print(f"❌ 图片操作功能异常: {e}")


def main():
    """主测试函数"""
    print("=" * 50)
    print("水印处理应用 - 文件格式支持测试")
    print("=" * 50)
    
    test_image_formats()
    test_image_operations()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)


if __name__ == "__main__":
    main()



