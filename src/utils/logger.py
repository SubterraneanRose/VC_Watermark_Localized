#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日志工具
Logger Utility

提供应用程序的日志记录功能
"""

import logging
import os
from pathlib import Path
from datetime import datetime


def setup_logger(name: str = "watermark_app", level: int = logging.INFO) -> logging.Logger:
    """设置并返回日志器"""
    
    # 创建日志目录
    log_dir = Path.home() / ".watermark_localized" / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建日志文件路径
    today = datetime.now().strftime("%Y-%m-%d")
    log_file = log_dir / f"watermark_{today}.log"
    
    # 创建日志器
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # 避免重复添加处理器
    if logger.handlers:
        return logger
    
    # 创建格式化器
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # 文件处理器
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    
    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    
    # 添加处理器到日志器
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger



