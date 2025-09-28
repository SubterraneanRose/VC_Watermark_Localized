#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
水印处理本地应用主程序入口
Watermark Localized Application

作者: GrayParrot116
邮箱: 571125369@qq.com
版本: 1.0.0
"""

import sys
import os
from pathlib import Path

# 设置 UTF-8 编码
if sys.platform.startswith('win'):
    # Windows 系统编码设置
    import locale
    try:
        # 尝试设置控制台编码为 UTF-8
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.detach())
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.detach())
    except Exception:
        pass

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.gui.main_window import MainWindow
from src.core.config_manager import ConfigManager
from src.utils.logger import setup_logger


def main():
    """主程序入口函数"""
    try:
        # 设置日志
        logger = setup_logger()
        logger.info("启动水印处理应用...")
        
        # 初始化配置管理器
        config_manager = ConfigManager()
        config_manager.load_config()
        
        # 创建并运行主窗口
        app = MainWindow(config_manager)
        app.run()
        
    except Exception as e:
        print(f"程序启动失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

