#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片处理工具
Image Utilities

提供图片处理相关的工具函数
"""

from PIL import Image, ImageOps
from pathlib import Path
from typing import List, Tuple, Optional, Union
import os


class ImageUtils:
    """图片处理工具类"""
    
    # 支持的图片格式
    SUPPORTED_FORMATS = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
    
    @staticmethod
    def is_supported_format(file_path: Union[str, Path]) -> bool:
        """检查文件是否为支持的图片格式"""
        file_path = Path(file_path)
        return file_path.suffix.lower() in ImageUtils.SUPPORTED_FORMATS
    
    @staticmethod
    def get_image_files(directory: Union[str, Path]) -> List[Path]:
        """获取目录中所有支持的图片文件"""
        directory = Path(directory)
        image_files = []
        
        if directory.is_dir():
            for file_path in directory.iterdir():
                if file_path.is_file() and ImageUtils.is_supported_format(file_path):
                    image_files.append(file_path)
        
        return sorted(image_files)
    
    @staticmethod
    def load_image(file_path: Union[str, Path]) -> Optional[Image.Image]:
        """安全地加载图片"""
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                return None
            
            if not ImageUtils.is_supported_format(file_path):
                return None
            
            image = Image.open(file_path)
            # 确保图片可以正常读取
            image.load()
            return image
            
        except Exception:
            return None
    
    @staticmethod
    def save_image(image: Image.Image, 
                   output_path: Union[str, Path], 
                   format: str = None,
                   quality: int = 95,
                   optimize: bool = True) -> bool:
        """安全地保存图片"""
        try:
            output_path = Path(output_path)
            
            # 确保输出目录存在
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # 保存图片
            save_kwargs = {
                'optimize': optimize
            }
            
            if format:
                save_kwargs['format'] = format.upper()
            elif output_path.suffix.lower() in ['.jpg', '.jpeg']:
                save_kwargs['format'] = 'JPEG'
                save_kwargs['quality'] = quality
            elif output_path.suffix.lower() == '.png':
                save_kwargs['format'] = 'PNG'
            
            image.save(output_path, **save_kwargs)
            return True
            
        except Exception:
            return False
    
    @staticmethod
    def resize_image(image: Image.Image, 
                    size: Tuple[int, int] = None,
                    max_size: int = None,
                    keep_aspect: bool = True) -> Image.Image:
        """调整图片尺寸"""
        if size:
            if keep_aspect:
                image.thumbnail(size, Image.Resampling.LANCZOS)
            else:
                image = image.resize(size, Image.Resampling.LANCZOS)
        
        elif max_size:
            image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
        
        return image
    
    @staticmethod
    def create_thumbnail(image: Image.Image, 
                        size: Tuple[int, int] = (200, 200),
                        keep_aspect: bool = True) -> Image.Image:
        """创建缩略图"""
        thumbnail = image.copy()
        thumbnail.thumbnail(size, Image.Resampling.LANCZOS)
        return thumbnail
    
    @staticmethod
    def get_image_info(image: Image.Image) -> dict:
        """获取图片信息"""
        return {
            'size': image.size,
            'mode': image.mode,
            'format': getattr(image, 'format', 'Unknown'),
            'width': image.width,
            'height': image.height
        }
    
    @staticmethod
    def convert_format(image: Image.Image, target_format: str) -> Image.Image:
        """转换图片格式"""
        if target_format.upper() == 'JPEG':
            # JPEG 不支持透明度，需要转换为 RGB
            if image.mode in ('RGBA', 'LA'):
                # 创建白色背景
                background = Image.new('RGB', image.size, (255, 255, 255))
                if image.mode == 'RGBA':
                    background.paste(image, mask=image.split()[-1])
                else:
                    background.paste(image)
                return background
            elif image.mode != 'RGB':
                return image.convert('RGB')
        
        elif target_format.upper() == 'PNG':
            # PNG 支持透明度
            if image.mode not in ('RGBA', 'LA'):
                return image.convert('RGBA')
        
        return image
    
    @staticmethod
    def generate_output_filename(input_path: Union[str, Path],
                               output_dir: Union[str, Path],
                               prefix: str = "",
                               suffix: str = "",
                               output_format: str = None) -> Path:
        """生成输出文件名"""
        input_path = Path(input_path)
        output_dir = Path(output_dir)
        
        # 获取文件名（不含扩展名）
        base_name = input_path.stem
        
        # 添加前缀和后缀
        new_name = f"{prefix}{base_name}{suffix}"
        
        # 确定输出格式
        if output_format:
            extension = f".{output_format.lower()}"
        else:
            extension = input_path.suffix
        
        return output_dir / f"{new_name}{extension}"
    
    @staticmethod
    def validate_output_path(output_path: Union[str, Path], 
                           input_path: Union[str, Path] = None) -> bool:
        """验证输出路径是否有效"""
        output_path = Path(output_path)
        input_path = Path(input_path) if input_path else None
        
        # 检查是否是输入文件本身
        if input_path and output_path.resolve() == input_path.resolve():
            return False
        
        # 检查输出目录是否可写
        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            return True
        except Exception:
            return False
    
    @staticmethod
    def get_file_size(file_path: Union[str, Path]) -> int:
        """获取文件大小（字节）"""
        try:
            return Path(file_path).stat().st_size
        except Exception:
            return 0
    
    @staticmethod
    def format_file_size(size_bytes: int) -> str:
        """格式化文件大小显示"""
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"



