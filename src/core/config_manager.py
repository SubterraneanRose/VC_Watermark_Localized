#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置管理器
Configuration Manager

负责管理应用程序的配置文件和设置
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional


class ConfigManager:
    """配置管理器类"""
    
    def __init__(self):
        """初始化配置管理器"""
        self.config_dir = Path.home() / ".watermark_localized"
        self.config_file = self.config_dir / "config.json"
        self.config = self._get_default_config()
        
        # 确保配置目录存在
        self.config_dir.mkdir(exist_ok=True)
    
    def _get_default_config(self) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            "app": {
                "name": "水印处理本地应用",
                "version": "1.0.0",
                "language": "zh_CN"
            },
            "file": {
                "supported_formats": ["jpg", "jpeg", "png", "bmp", "tiff"],
                "output_format": "png",
                "quality": 95,
                "max_image_size": 4096
            },
            "watermark": {
                "text": "水印",
                "font_size": 24,
                "opacity": 0.7,
                "position": "bottom_right",
                "color": "#FFFFFF"
            },
            "ui": {
                "window_size": [1200, 800],
                "theme": "light",
                "show_thumbnails": True
            },
            "export": {
                "naming_rule": "original",
                "prefix": "wm_",
                "suffix": "_watermarked",
                "output_dir": ""
            }
        }
    
    def load_config(self) -> bool:
        """加载配置文件"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    self.config.update(loaded_config)
                return True
        except Exception as e:
            print(f"加载配置文件失败: {e}")
        return False
    
    def save_config(self) -> bool:
        """保存配置文件"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存配置文件失败: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any) -> None:
        """设置配置值"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
    
    def reset_to_default(self) -> None:
        """重置为默认配置"""
        self.config = self._get_default_config()
        self.save_config()



