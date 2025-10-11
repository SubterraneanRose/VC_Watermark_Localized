#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
高级功能测试
Advanced Features Test

测试第四阶段的所有高级功能
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.watermark_engine import WatermarkEngine
from src.utils.image_utils import ImageUtils
from PIL import Image
import tempfile
import os


def test_color_watermark():
    """测试彩色水印"""
    print("测试彩色水印...")
    
    try:
        engine = WatermarkEngine()
        test_image = Image.new('RGB', (400, 300), color='lightblue')
        
        # 测试不同颜色
        colors = [
            (255, 0, 0),    # 红色
            (0, 255, 0),    # 绿色
            (0, 0, 255),    # 蓝色
            (255, 255, 0),  # 黄色
        ]
        
        for color in colors:
            watermarked = engine.apply_text_watermark(
                test_image,
                text="彩色水印",
                color=color,
                opacity=0.8
            )
        
        print("✅ 彩色水印功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 彩色水印失败: {e}")
        return False


def test_outline_effect():
    """测试描边效果"""
    print("\n测试描边效果...")
    
    try:
        engine = WatermarkEngine()
        test_image = Image.new('RGB', (400, 300), color='white')
        
        # 测试描边
        watermarked = engine.apply_text_watermark(
            test_image,
            text="描边测试",
            color=(255, 255, 255),
            outline_enabled=True,
            outline_width=2,
            opacity=1.0
        )
        
        print("✅ 描边效果功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 描边效果失败: {e}")
        return False


def test_image_watermark():
    """测试图片水印"""
    print("\n测试图片水印...")
    
    try:
        engine = WatermarkEngine()
        base_image = Image.new('RGB', (500, 400), color='lightgray')
        
        # 创建测试水印图片（带透明通道）
        watermark = Image.new('RGBA', (100, 100), (255, 0, 0, 128))
        
        # 测试不同缩放
        for scale in [0.5, 1.0, 1.5]:
            result = engine.apply_image_watermark(
                base_image,
                watermark,
                scale=scale,
                opacity=0.7,
                position="右下"
            )
        
        print("✅ 图片水印功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 图片水印失败: {e}")
        return False


def test_watermark_rotation():
    """测试水印旋转"""
    print("\n测试水印旋转...")
    
    try:
        engine = WatermarkEngine()
        watermark = Image.new('RGBA', (100, 50), (0, 0, 255, 200))
        
        # 测试旋转
        for angle in [0, 45, 90, 180, 270]:
            rotated = engine.rotate_watermark(watermark, angle)
        
        print("✅ 水印旋转功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 水印旋转失败: {e}")
        return False


def test_watermark_flip():
    """测试水印翻转"""
    print("\n测试水印翻转...")
    
    try:
        engine = WatermarkEngine()
        watermark = Image.new('RGBA', (100, 50), (0, 255, 0, 200))
        
        # 测试水平翻转
        h_flipped = engine.flip_watermark(watermark, horizontal=True)
        
        # 测试垂直翻转
        v_flipped = engine.flip_watermark(watermark, horizontal=False)
        
        print("✅ 水印翻转功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 水印翻转失败: {e}")
        return False


def test_image_quality():
    """测试图片质量调节"""
    print("\n测试图片质量调节...")
    
    try:
        test_image = Image.new('RGB', (200, 200), color='blue')
        
        with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp_file:
            test_path = tmp_file.name
        
        # 测试不同质量
        for quality in [50, 75, 95, 100]:
            if ImageUtils.save_image(test_image, test_path, quality=quality):
                file_size = os.path.getsize(test_path)
                # 质量越高，文件越大（一般情况）
        
        os.unlink(test_path)
        print("✅ 图片质量调节功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 图片质量调节失败: {e}")
        return False


def test_image_resize():
    """测试图片尺寸调整"""
    print("\n测试图片尺寸调整...")
    
    try:
        test_image = Image.new('RGB', (400, 300), color='green')
        
        # 测试不同缩放比例
        scales = [50, 100, 150, 200]
        for scale_percent in scales:
            new_width = int(400 * scale_percent / 100)
            new_height = int(300 * scale_percent / 100)
            resized = test_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            if resized.size == (new_width, new_height):
                continue
            else:
                print(f"❌ 缩放 {scale_percent}% 失败")
                return False
        
        print("✅ 图片尺寸调整功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 图片尺寸调整失败: {e}")
        return False


def main():
    """主测试函数"""
    print("=" * 60)
    print("水印处理应用 - 第四阶段高级功能测试")
    print("=" * 60)
    
    test_results = []
    
    # 运行各项测试
    test_results.append(test_color_watermark())
    test_results.append(test_outline_effect())
    test_results.append(test_image_watermark())
    test_results.append(test_watermark_rotation())
    test_results.append(test_watermark_flip())
    test_results.append(test_image_quality())
    test_results.append(test_image_resize())
    
    # 统计结果
    passed = sum(test_results)
    total = len(test_results)
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！第四阶段高级功能开发成功！")
    else:
        print("⚠️ 部分测试失败，需要进一步调试")
    
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

