#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
打包构建脚本
Build Script

自动化打包流程
"""

import subprocess
import sys
import os
from pathlib import Path
import shutil

def clean_build_files():
    """清理之前的构建文件"""
    print("清理构建文件...")
    
    dirs_to_clean = ['build', 'dist', '__pycache__']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"  [OK] 删除 {dir_name}/")
    
    # 清理 .pyc 文件
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.pyc'):
                os.remove(os.path.join(root, file))

def check_dependencies():
    """检查必要的依赖"""
    print("\n检查依赖...")
    
    try:
        import PIL
        print("  [OK] Pillow 已安装")
    except ImportError:
        print("  [ERROR] Pillow 未安装")
        return False
    
    try:
        import PyInstaller
        print("  [OK] PyInstaller 已安装")
    except ImportError:
        print("  [ERROR] PyInstaller 未安装，正在安装...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
    
    return True

def build_executable():
    """构建可执行文件"""
    print("\n开始打包...")
    
    # 方式1：使用 spec 文件
    if os.path.exists('build.spec'):
        print("使用 build.spec 配置文件打包...")
        cmd = [
            sys.executable,
            '-m',
            'PyInstaller',
            'build.spec',
            '--clean',
            '--noconfirm',
        ]
    else:
        # 方式2：直接打包
        print("使用默认配置打包...")
        cmd = [
            sys.executable,
            '-m',
            'PyInstaller',
            '--onefile',
            '--windowed',
            '--name=WatermarkApp',
            '--icon=assets/icons/app.ico',
            '--add-data=assets;assets',
            '--hidden-import=PIL._tkinter_finder',
            '--clean',
            '--noconfirm',
            'main.py',
        ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("  [OK] 打包成功！")
        return True
    except subprocess.CalledProcessError as e:
        print(f"  [ERROR] 打包失败: {e}")
        print(f"  错误输出: {e.stderr}")
        return False

def check_output():
    """检查输出文件"""
    print("\n检查输出文件...")
    
    dist_dir = Path('dist')
    if not dist_dir.exists():
        print("  [ERROR] dist 目录不存在")
        return False
    
    exe_files = list(dist_dir.glob('*.exe'))
    if not exe_files:
        print("  [ERROR] 未找到 .exe 文件")
        return False
    
    for exe_file in exe_files:
        size_mb = exe_file.stat().st_size / (1024 * 1024)
        print(f"  [OK] {exe_file.name}")
        print(f"     大小: {size_mb:.2f} MB")
        print(f"     路径: {exe_file.absolute()}")
    
    return True

def main():
    """主函数"""
    print("=" * 60)
    print("水印处理应用 - Windows 打包工具")
    print("=" * 60)
    
    # 1. 清理
    clean_build_files()
    
    # 2. 检查依赖
    if not check_dependencies():
        print("\n[ERROR] 依赖检查失败，请先安装必要的包")
        return False
    
    # 3. 打包
    if not build_executable():
        print("\n[ERROR] 打包失败")
        return False
    
    # 4. 检查输出
    if not check_output():
        print("\n[ERROR] 输出文件检查失败")
        return False
    
    print("\n" + "=" * 60)
    print("[SUCCESS] 打包完成！")
    print("=" * 60)
    print("\n下一步：")
    print("  1. 在 dist/ 目录中找到 WatermarkApp.exe")
    print("  2. 双击运行测试")
    print("  3. 测试所有功能")
    print("  4. 准备发布")
    print()
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
