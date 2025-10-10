#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模板管理器
Template Manager

负责管理水印模板的保存、加载和管理
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime


class WatermarkTemplate:
    """水印模板类"""
    
    def __init__(self, name: str, settings: Dict[str, Any]):
        """初始化模板"""
        self.name = name
        self.settings = settings
        self.created_at = datetime.now().isoformat()
        self.modified_at = self.created_at
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'name': self.name,
            'settings': self.settings,
            'created_at': self.created_at,
            'modified_at': self.modified_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'WatermarkTemplate':
        """从字典创建模板"""
        template = cls(data['name'], data['settings'])
        template.created_at = data.get('created_at', template.created_at)
        template.modified_at = data.get('modified_at', template.modified_at)
        return template
    
    def update_settings(self, settings: Dict[str, Any]):
        """更新设置"""
        self.settings.update(settings)
        self.modified_at = datetime.now().isoformat()


class TemplateManager:
    """模板管理器类"""
    
    def __init__(self):
        """初始化模板管理器"""
        self.template_dir = Path.home() / ".watermark_localized" / "templates"
        self.template_file = self.template_dir / "templates.json"
        self.templates: Dict[str, WatermarkTemplate] = {}
        
        # 确保模板目录存在
        self.template_dir.mkdir(parents=True, exist_ok=True)
        
        # 加载现有模板
        self.load_all_templates()
    
    def save_template(self, name: str, settings: Dict[str, Any]) -> bool:
        """保存模板"""
        try:
            # 检查模板是否已存在
            if name in self.templates:
                # 更新现有模板
                self.templates[name].update_settings(settings)
            else:
                # 创建新模板
                self.templates[name] = WatermarkTemplate(name, settings)
            
            # 保存到文件
            self._save_to_file()
            return True
            
        except Exception as e:
            print(f"保存模板失败: {e}")
            return False
    
    def load_template(self, name: str) -> Optional[Dict[str, Any]]:
        """加载模板"""
        template = self.templates.get(name)
        if template:
            return template.settings
        return None
    
    def delete_template(self, name: str) -> bool:
        """删除模板"""
        try:
            if name in self.templates:
                del self.templates[name]
                self._save_to_file()
                return True
            return False
            
        except Exception as e:
            print(f"删除模板失败: {e}")
            return False
    
    def get_template_list(self) -> List[str]:
        """获取模板列表"""
        return list(self.templates.keys())
    
    def get_template_info(self, name: str) -> Optional[Dict[str, Any]]:
        """获取模板信息"""
        template = self.templates.get(name)
        if template:
            return template.to_dict()
        return None
    
    def rename_template(self, old_name: str, new_name: str) -> bool:
        """重命名模板"""
        try:
            if old_name in self.templates and new_name not in self.templates:
                template = self.templates[old_name]
                template.name = new_name
                template.modified_at = datetime.now().isoformat()
                
                self.templates[new_name] = template
                del self.templates[old_name]
                
                self._save_to_file()
                return True
            return False
            
        except Exception as e:
            print(f"重命名模板失败: {e}")
            return False
    
    def export_template(self, name: str, export_path: str) -> bool:
        """导出模板到文件"""
        try:
            template = self.templates.get(name)
            if template:
                export_file = Path(export_path)
                with open(export_file, 'w', encoding='utf-8') as f:
                    json.dump(template.to_dict(), f, ensure_ascii=False, indent=2)
                return True
            return False
            
        except Exception as e:
            print(f"导出模板失败: {e}")
            return False
    
    def import_template(self, import_path: str) -> bool:
        """从文件导入模板"""
        try:
            import_file = Path(import_path)
            if not import_file.exists():
                return False
            
            with open(import_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            template = WatermarkTemplate.from_dict(data)
            
            # 如果模板名已存在，添加后缀
            original_name = template.name
            counter = 1
            while template.name in self.templates:
                template.name = f"{original_name}_{counter}"
                counter += 1
            
            self.templates[template.name] = template
            self._save_to_file()
            return True
            
        except Exception as e:
            print(f"导入模板失败: {e}")
            return False
    
    def load_all_templates(self):
        """加载所有模板"""
        try:
            if self.template_file.exists():
                with open(self.template_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                self.templates = {}
                for template_data in data.get('templates', []):
                    template = WatermarkTemplate.from_dict(template_data)
                    self.templates[template.name] = template
                    
        except Exception as e:
            print(f"加载模板失败: {e}")
            self.templates = {}
    
    def _save_to_file(self):
        """保存模板到文件"""
        try:
            data = {
                'templates': [template.to_dict() for template in self.templates.values()],
                'version': '1.0'
            }
            
            with open(self.template_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            print(f"保存模板文件失败: {e}")
    
    def create_default_templates(self):
        """创建默认模板"""
        default_templates = [
            {
                'name': '默认水印',
                'settings': {
                    'text': '水印',
                    'font_name': 'Arial',
                    'font_size': 24,
                    'color': (255, 255, 255),
                    'opacity': 0.7,
                    'position': '右下'
                }
            },
            {
                'name': '版权信息',
                'settings': {
                    'text': '© 2025 版权所有',
                    'font_name': 'Arial',
                    'font_size': 18,
                    'color': (255, 255, 255),
                    'opacity': 0.6,
                    'position': '右下'
                }
            },
            {
                'name': '作者署名',
                'settings': {
                    'text': 'Photo by Author',
                    'font_name': 'Arial',
                    'font_size': 20,
                    'color': (200, 200, 200),
                    'opacity': 0.8,
                    'position': '左下'
                }
            }
        ]
        
        for template_data in default_templates:
            if template_data['name'] not in self.templates:
                self.save_template(template_data['name'], template_data['settings'])

