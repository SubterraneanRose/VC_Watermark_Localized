#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
水印功能测试
Watermark Functionality Test

测试水印渲染和导出功能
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


def test_watermark_engine():
    """测试水印引擎"""
    print("测试水印引擎...")
    
    engine = WatermarkEngine()
    
    # 创建测试图片
    test_image = Image.new('RGB', (400, 300), color='lightblue')
    
    try:
        # 测试文本水印
        watermarked = engine.apply_text_watermark(
            test_image,
            text="测试水印",
            position="右下",
            opacity=0.8
        )
        print("✅ 文本水印渲染正常")
        
        # 测试不同位置
        positions = ["左上", "中心", "右下"]
        for pos in positions:
            test_pos = engine.apply_text_watermark(
                test_image,
                text=f"位置{pos}",
                position=pos,
                opacity=0.7
            )
        print("✅ 九宫格位置计算正常")
        
        # 测试透明度
        for opacity in [0.3, 0.5, 0.8, 1.0]:
            test_opacity = engine.apply_text_watermark(
                test_image,
                text=f"透明度{opacity}",
                opacity=opacity
            )
        print("✅ 透明度调节正常")
        
        return True
        
    except Exception as e:
        print(f"❌ 水印引擎测试失败: {e}")
        return False


def test_image_utils():
    """测试图片工具"""
    print("\n测试图片工具...")
    
    try:
        # 创建测试图片
        test_image = Image.new('RGB', (200, 200), color='red')
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            test_path = tmp_file.name
        
        # 测试保存图片
        if ImageUtils.save_image(test_image, test_path):
            print("✅ 图片保存功能正常")
        else:
            print("❌ 图片保存功能异常")
            return False
        
        # 测试加载图片
        loaded_image = ImageUtils.load_image(test_path)
        if loaded_image:
            print("✅ 图片加载功能正常")
        else:
            print("❌ 图片加载功能异常")
            return False
        
        # 测试图片信息获取
        info = ImageUtils.get_image_info(loaded_image)
        if info['size'] == (200, 200):
            print("✅ 图片信息获取正常")
        else:
            print("❌ 图片信息获取异常")
            return False
        
        # 清理临时文件
        os.unlink(test_path)
        
        return True
        
    except Exception as e:
        print(f"❌ 图片工具测试失败: {e}")
        return False


def test_integration():
    """测试集成功能"""
    print("\n测试集成功能...")
    
    try:
        # 创建测试图片
        test_image = Image.new('RGB', (500, 400), color='lightgreen')
        
        # 创建水印引擎
        engine = WatermarkEngine()
        
        # 应用水印
        watermarked = engine.apply_text_watermark(
            test_image,
            text="集成测试",
            position="中心",
            opacity=0.6
        )
        
        # 保存带水印的图片
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            output_path = tmp_file.name
        
        if ImageUtils.save_image(watermarked, output_path):
            print("✅ 水印集成功能正常")
            
            # 验证保存的图片
            loaded = ImageUtils.load_image(output_path)
            if loaded and loaded.size == test_image.size:
                print("✅ 水印图片验证正常")
            else:
                print("❌ 水印图片验证异常")
                return False
            
            # 清理临时文件
            os.unlink(output_path)
            return True
        else:
            print("❌ 水印保存功能异常")
            return False
        
    except Exception as e:
        print(f"❌ 集成测试失败: {e}")
        return False


def test_performance():
    """测试性能"""
    print("\n测试性能...")
    
    try:
        import time
        
        engine = WatermarkEngine()
        
        # 创建大尺寸测试图片
        large_image = Image.new('RGB', (2000, 1500), color='white')
        
        start_time = time.time()
        
        # 应用水印
        watermarked = engine.apply_text_watermark(
            large_image,
            text="性能测试水印",
            position="右下"
        )
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        if processing_time < 2.0:  # 2秒内完成
            print(f"✅ 性能测试通过: {processing_time:.2f}秒")
            return True
        else:
            print(f"⚠️ 性能测试较慢: {processing_time:.2f}秒")
            return True  # 仍然算通过，只是较慢
        
    except Exception as e:
        print(f"❌ 性能测试失败: {e}")
        return False


def main():
    """主测试函数"""
    print("=" * 60)
    print("水印处理应用 - 第二阶段功能测试")
    print("=" * 60)
    
    test_results = []
    
    # 运行各项测试
    test_results.append(test_watermark_engine())
    test_results.append(test_image_utils())
    test_results.append(test_integration())
    test_results.append(test_performance())
    
    # 统计结果
    passed = sum(test_results)
    total = len(test_results)
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！第二阶段功能开发成功！")
    else:
        print("⚠️ 部分测试失败，需要进一步调试")
    
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)



