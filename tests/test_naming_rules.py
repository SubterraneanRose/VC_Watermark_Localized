#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件命名规则测试
Naming Rules Test

测试导出文件命名规则功能
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.utils.image_utils import ImageUtils
import tempfile
import os


def test_original_naming():
    """测试保留原文件名"""
    print("测试保留原文件名...")
    
    try:
        input_file = Path("/test/image.jpg")
        output_dir = Path("/output")
        
        result = ImageUtils.generate_output_filename(
            input_file, output_dir, prefix="", suffix=""
        )
        
        expected = Path("/output/image.jpg")
        
        if result == expected:
            print(f"✅ 原文件名保留正确: {result.name}")
            return True
        else:
            print(f"❌ 原文件名错误: 期望 {expected.name}, 实际 {result.name}")
            return False
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False


def test_prefix_naming():
    """测试添加前缀"""
    print("\n测试添加前缀...")
    
    try:
        input_file = Path("/test/photo.png")
        output_dir = Path("/output")
        
        result = ImageUtils.generate_output_filename(
            input_file, output_dir, prefix="wm_", suffix=""
        )
        
        expected_name = "wm_photo.png"
        
        if result.name == expected_name:
            print(f"✅ 前缀添加正确: {result.name}")
            return True
        else:
            print(f"❌ 前缀错误: 期望 {expected_name}, 实际 {result.name}")
            return False
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False


def test_suffix_naming():
    """测试添加后缀"""
    print("\n测试添加后缀...")
    
    try:
        input_file = Path("/test/picture.jpg")
        output_dir = Path("/output")
        
        result = ImageUtils.generate_output_filename(
            input_file, output_dir, prefix="", suffix="_watermarked"
        )
        
        expected_name = "picture_watermarked.jpg"
        
        if result.name == expected_name:
            print(f"✅ 后缀添加正确: {result.name}")
            return True
        else:
            print(f"❌ 后缀错误: 期望 {expected_name}, 实际 {result.name}")
            return False
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False


def test_both_prefix_suffix():
    """测试同时使用前缀和后缀"""
    print("\n测试前缀+后缀组合...")
    
    try:
        input_file = Path("/test/sample.png")
        output_dir = Path("/output")
        
        result = ImageUtils.generate_output_filename(
            input_file, output_dir, prefix="wm_", suffix="_final"
        )
        
        expected_name = "wm_sample_final.png"
        
        if result.name == expected_name:
            print(f"✅ 前缀+后缀组合正确: {result.name}")
            return True
        else:
            print(f"❌ 组合错误: 期望 {expected_name}, 实际 {result.name}")
            return False
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False


def test_special_characters():
    """测试特殊字符处理"""
    print("\n测试特殊字符...")
    
    try:
        input_file = Path("/test/我的图片 (1).jpg")
        output_dir = Path("/output")
        
        result = ImageUtils.generate_output_filename(
            input_file, output_dir, prefix="", suffix="_已处理"
        )
        
        expected_name = "我的图片 (1)_已处理.jpg"
        
        if result.name == expected_name:
            print(f"✅ 特殊字符处理正确: {result.name}")
            return True
        else:
            print(f"❌ 特殊字符错误: 期望 {expected_name}, 实际 {result.name}")
            return False
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False


def main():
    """主测试函数"""
    print("=" * 60)
    print("文件命名规则功能测试")
    print("=" * 60)
    
    test_results = []
    
    # 运行各项测试
    test_results.append(test_original_naming())
    test_results.append(test_prefix_naming())
    test_results.append(test_suffix_naming())
    test_results.append(test_both_prefix_suffix())
    test_results.append(test_special_characters())
    
    # 统计结果
    passed = sum(test_results)
    total = len(test_results)
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！文件命名规则功能正常！")
    else:
        print("⚠️ 部分测试失败，需要进一步调试")
    
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

