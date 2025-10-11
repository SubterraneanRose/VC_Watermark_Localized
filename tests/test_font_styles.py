#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体样式测试
Font Styles Test

测试粗体和斜体效果
"""

import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.watermark_engine import WatermarkEngine
from PIL import Image


def test_bold_italic_styles():
    """测试粗体和斜体样式"""
    print("=" * 60)
    print("字体样式测试")
    print("=" * 60)
    
    engine = WatermarkEngine()
    test_image = Image.new('RGB', (400, 300), color='white')
    
    test_cases = [
        ("普通", False, False),
        ("粗体", True, False),
        ("斜体", False, True),
        ("粗斜体", True, True),
    ]
    
    all_passed = True
    
    for name, bold, italic in test_cases:
        try:
            watermarked = engine.apply_text_watermark(
                test_image,
                text=f"{name}测试",
                font_size=30,
                color=(0, 0, 0),
                bold=bold,
                italic=italic,
                opacity=1.0,
                position="中心"
            )
            print(f"✅ {name}: 渲染成功")
        except Exception as e:
            print(f"❌ {name}: 渲染失败 - {e}")
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 字体样式测试通过！")
        print("注意: 粗体效果使用模拟实现（多次绘制）")
        print("     斜体效果取决于系统字体是否支持")
    else:
        print("⚠️ 部分样式测试失败")
    print("=" * 60)
    
    return all_passed


if __name__ == "__main__":
    success = test_bold_italic_styles()
    sys.exit(0 if success else 1)

