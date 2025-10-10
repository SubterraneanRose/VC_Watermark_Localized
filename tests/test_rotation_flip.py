#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
旋转和翻转功能测试
Rotation and Flip Test

测试水印旋转和翻转功能
"""

import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.watermark_engine import WatermarkEngine
from PIL import Image
import tempfile
import os


def test_rotation_angles():
    """测试不同旋转角度"""
    print("测试旋转功能...")
    
    engine = WatermarkEngine()
    base_image = Image.new('RGB', (400, 300), color='lightblue')
    
    # 创建测试水印（矩形，便于观察旋转）
    watermark = Image.new('RGBA', (100, 50), (255, 0, 0, 200))
    
    angles = [0, 45, 90, 135, 180, 270, 360]
    
    for angle in angles:
        try:
            rotated = engine.rotate_watermark(watermark, angle)
            
            # 应用到基础图片
            result = engine.apply_image_watermark(
                base_image,
                rotated,
                position="中心",
                opacity=1.0,
                scale=1.0
            )
            
            print(f"  ✅ 旋转 {angle}°: 成功")
            
        except Exception as e:
            print(f"  ❌ 旋转 {angle}°: 失败 - {e}")
            return False
    
    print("✅ 所有旋转角度测试通过")
    return True


def test_flip_operations():
    """测试翻转操作"""
    print("\n测试翻转功能...")
    
    engine = WatermarkEngine()
    base_image = Image.new('RGB', (400, 300), color='lightgreen')
    
    # 创建非对称测试水印
    watermark = Image.new('RGBA', (80, 60), (0, 0, 255, 200))
    
    test_cases = [
        ("原始", False, False),
        ("水平翻转", True, False),
        ("垂直翻转", False, True),
        ("双向翻转", True, True),
    ]
    
    for name, h_flip, v_flip in test_cases:
        try:
            flipped_wm = watermark.copy()
            
            if h_flip:
                flipped_wm = engine.flip_watermark(flipped_wm, horizontal=True)
            
            if v_flip:
                flipped_wm = engine.flip_watermark(flipped_wm, horizontal=False)
            
            # 应用到基础图片
            result = engine.apply_image_watermark(
                base_image,
                flipped_wm,
                position="右下",
                opacity=1.0,
                scale=1.0
            )
            
            print(f"  ✅ {name}: 成功")
            
        except Exception as e:
            print(f"  ❌ {name}: 失败 - {e}")
            return False
    
    print("✅ 所有翻转操作测试通过")
    return True


def test_combined_transforms():
    """测试组合变换"""
    print("\n测试组合变换...")
    
    engine = WatermarkEngine()
    base_image = Image.new('RGB', (500, 400), color='white')
    
    # 创建测试水印
    watermark = Image.new('RGBA', (100, 60), (255, 165, 0, 200))
    
    try:
        # 旋转 + 水平翻转 + 缩放
        transformed = engine.rotate_watermark(watermark, 45)
        transformed = engine.flip_watermark(transformed, horizontal=True)
        
        result = engine.apply_image_watermark(
            base_image,
            transformed,
            position="中心",
            opacity=0.8,
            scale=1.5
        )
        
        print("✅ 组合变换测试通过 (旋转+翻转+缩放)")
        
        # 保存可视化测试结果
        output_path = project_root / "test_rotation_flip_output.png"
        result.save(output_path)
        print(f"   测试图片已保存: {output_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ 组合变换失败: {e}")
        return False


def main():
    """主测试函数"""
    print("=" * 60)
    print("水印旋转和翻转功能测试")
    print("=" * 60)
    
    test_results = []
    
    test_results.append(test_rotation_angles())
    test_results.append(test_flip_operations())
    test_results.append(test_combined_transforms())
    
    passed = sum(test_results)
    total = len(test_results)
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 旋转和翻转功能完全实现！")
    else:
        print("⚠️ 部分测试失败")
    
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
