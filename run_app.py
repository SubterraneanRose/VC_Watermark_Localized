#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
应用程序启动脚本
Application Launcher

处理编码问题并启动主应用程序
"""

import sys
import os
import locale
from pathlib import Path

def setup_encoding():
    """设置编码环境"""
    try:
        # 设置环境变量
        os.environ['PYTHONIOENCODING'] = 'utf-8'
        
        # 设置控制台编码
        if sys.platform.startswith('win'):
            # Windows 系统
            try:
                # 设置控制台代码页为 UTF-8
                os.system('chcp 65001 > nul')
            except:
                pass
        elif sys.platform.startswith('linux'):
            # Linux 系统
            try:
                locale.setlocale(locale.LC_ALL, 'C.UTF-8')
            except:
                try:
                    locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')
                except:
                    pass
        
        print("编码环境设置完成")
        
    except Exception as e:
        print(f"编码设置警告: {e}")

def main():
    """主函数"""
    print("=" * 50)
    print("水印处理本地应用启动器")
    print("=" * 50)
    
    # 设置编码
    setup_encoding()
    
    # 添加项目根目录到 Python 路径
    project_root = Path(__file__).parent
    sys.path.insert(0, str(project_root))
    
    try:
        # 导入并启动应用程序
        from src.gui.main_window import MainWindow
        from src.core.config_manager import ConfigManager
        from src.utils.logger import setup_logger
        
        print("正在启动应用程序...")
        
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
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()