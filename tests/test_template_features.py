#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模板功能测试
Template Features Test

测试模板管理功能
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.template_manager import TemplateManager, WatermarkTemplate
import tempfile
import os
import json


def test_template_creation():
    """测试模板创建"""
    print("测试模板创建...")
    
    try:
        manager = TemplateManager()
        
        # 创建测试模板
        test_settings = {
            'text': '测试水印',
            'font_name': 'Arial',
            'font_size': 24,
            'color': (255, 255, 255),
            'opacity': 0.7,
            'position': '右下'
        }
        
        result = manager.save_template('测试模板', test_settings)
        
        if result:
            print("✅ 模板创建成功")
            return True
        else:
            print("❌ 模板创建失败")
            return False
            
    except Exception as e:
        print(f"❌ 模板创建异常: {e}")
        return False


def test_template_load():
    """测试模板加载"""
    print("\n测试模板加载...")
    
    try:
        manager = TemplateManager()
        
        # 保存模板
        test_settings = {
            'text': '加载测试',
            'opacity': 0.8,
            'position': '中心'
        }
        manager.save_template('加载测试模板', test_settings)
        
        # 加载模板
        loaded_settings = manager.load_template('加载测试模板')
        
        if loaded_settings and loaded_settings['text'] == '加载测试':
            print("✅ 模板加载成功")
            return True
        else:
            print("❌ 模板加载失败")
            return False
            
    except Exception as e:
        print(f"❌ 模板加载异常: {e}")
        return False


def test_template_delete():
    """测试模板删除"""
    print("\n测试模板删除...")
    
    try:
        manager = TemplateManager()
        
        # 创建模板
        manager.save_template('待删除模板', {'text': 'test'})
        
        # 删除模板
        result = manager.delete_template('待删除模板')
        
        if result:
            # 验证已删除
            loaded = manager.load_template('待删除模板')
            if loaded is None:
                print("✅ 模板删除成功")
                return True
            else:
                print("❌ 模板未真正删除")
                return False
        else:
            print("❌ 模板删除失败")
            return False
            
    except Exception as e:
        print(f"❌ 模板删除异常: {e}")
        return False


def test_template_list():
    """测试模板列表"""
    print("\n测试模板列表...")
    
    try:
        manager = TemplateManager()
        
        # 添加几个模板
        for i in range(3):
            manager.save_template(f'测试模板{i}', {'text': f'test{i}'})
        
        # 获取列表
        template_list = manager.get_template_list()
        
        if len(template_list) >= 3:
            print(f"✅ 模板列表功能正常 (共 {len(template_list)} 个模板)")
            return True
        else:
            print("❌ 模板列表功能异常")
            return False
            
    except Exception as e:
        print(f"❌ 模板列表异常: {e}")
        return False


def test_template_export_import():
    """测试模板导入导出"""
    print("\n测试模板导入导出...")
    
    try:
        manager = TemplateManager()
        
        # 创建测试模板
        test_settings = {
            'text': '导出导入测试',
            'font_size': 30,
            'opacity': 0.9
        }
        manager.save_template('导出测试模板', test_settings)
        
        # 导出模板
        with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as tmp_file:
            export_path = tmp_file.name
        
        if manager.export_template('导出测试模板', export_path):
            print("  ✅ 模板导出成功")
            
            # 导入模板
            if manager.import_template(export_path):
                print("  ✅ 模板导入成功")
                
                # 清理
                os.unlink(export_path)
                return True
            else:
                print("  ❌ 模板导入失败")
                os.unlink(export_path)
                return False
        else:
            print("  ❌ 模板导出失败")
            return False
            
    except Exception as e:
        print(f"❌ 导入导出异常: {e}")
        return False


def test_default_templates():
    """测试默认模板"""
    print("\n测试默认模板...")
    
    try:
        manager = TemplateManager()
        manager.create_default_templates()
        
        template_list = manager.get_template_list()
        default_templates = ['默认水印', '版权信息', '作者署名']
        
        found = sum(1 for name in default_templates if name in template_list)
        
        if found >= 2:
            print(f"✅ 默认模板创建成功 (找到 {found} 个)")
            return True
        else:
            print("❌ 默认模板创建不完整")
            return False
            
    except Exception as e:
        print(f"❌ 默认模板异常: {e}")
        return False


def main():
    """主测试函数"""
    print("=" * 60)
    print("水印处理应用 - 第三阶段模板功能测试")
    print("=" * 60)
    
    test_results = []
    
    # 运行各项测试
    test_results.append(test_template_creation())
    test_results.append(test_template_load())
    test_results.append(test_template_delete())
    test_results.append(test_template_list())
    test_results.append(test_template_export_import())
    test_results.append(test_default_templates())
    
    # 统计结果
    passed = sum(test_results)
    total = len(test_results)
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！第三阶段模板功能开发成功！")
    else:
        print("⚠️ 部分测试失败，需要进一步调试")
    
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

