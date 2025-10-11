#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
斜体效果可视化测试
Italic Effect Visual Test

生成测试图片验证斜体效果
"""

import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.watermark_engine import WatermarkEngine
from PIL import Image
import tempfile


def create_visual_test():
    """创建可视化测试图片"""
    print("=" * 60)
    print("斜体效果可视化测试")
    print("=" * 60)
    
    engine = WatermarkEngine()
    
    # 创建测试图片（白色背景，便于观察）
    test_image = Image.new('RGB', (800, 600), color='white')
    
    # 测试不同组合
    test_cases = [
        ("Normal Text", 50, False, False),
        ("Bold Text", 150, True, False),
        ("Italic Text", 250, False, True),
        ("Bold Italic", 350, True, True),
    ]
    
    for text, y_offset, bold, italic in test_cases:
        try:
            result = engine.apply_text_watermark(
                test_image,
                text=text,
                font_size=40,
                color=(0, 0, 0),  # 黑色
                bold=bold,
                italic=italic,
                opacity=1.0,
                position="左上"
            )
            test_image = result
            print(f"✅ {text}: 已添加到测试图片")
        except Exception as e:
            print(f"❌ {text}: 失败 - {e}")
    
    # 保存测试图片
    output_path = project_root / "test_italic_output.png"
    test_image.save(output_path)
    
    print(f"\n测试图片已保存到: {output_path}")
    print("请打开图片查看斜体效果是否正确")
    print("=" * 60)
    
    return True


if __name__ == "__main__":
    create_visual_test()

