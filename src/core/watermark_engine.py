#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
水印渲染引擎
Watermark Engine

负责处理各种类型的水印渲染
"""

from PIL import Image, ImageDraw, ImageFont
from typing import Tuple, Optional, Union
import os
import sys
import math

# 导入文本变换工具
try:
    from ..utils.text_transform import create_italic_text_image
    ITALIC_TRANSFORM_AVAILABLE = True
except ImportError:
    ITALIC_TRANSFORM_AVAILABLE = False


class WatermarkEngine:
    """水印渲染引擎类"""
    
    def __init__(self):
        """初始化水印引擎"""
        self.default_font_size = 24
        self.default_color = (255, 255, 255)  # 白色
        self.default_opacity = 0.7
    
    def get_system_fonts(self) -> list:
        """获取系统可用字体列表"""
        try:
            # 尝试获取系统字体
            import tkinter as tk
            import tkinter.font as tkFont
            root = tk.Tk()
            root.withdraw()  # 隐藏窗口
            
            # 获取字体列表
            fonts = list(tkFont.families())
            root.destroy()
            
            # 过滤常用中文字体
            chinese_fonts = []
            for font in fonts:
                if any(keyword in font.lower() for keyword in ['simsun', 'simhei', 'microsoft', 'yahei', 'arial', 'times']):
                    chinese_fonts.append(font)
            
            return chinese_fonts if chinese_fonts else ['Microsoft YaHei', 'Arial', 'Times New Roman']
            
        except Exception:
            # 如果获取失败，返回默认字体
            return ['Microsoft YaHei', 'Arial', 'Times New Roman']
    
    def get_font(self, font_name: str = "Arial", font_size: int = None, 
                 bold: bool = False, italic: bool = False) -> Optional[ImageFont.FreeTypeFont]:
        """获取字体对象"""
        if font_size is None:
            font_size = self.default_font_size
        
        # 尝试加载带样式的字体
        if font_name and font_name != "default":
            # 尝试加载粗体/斜体变体
            font_variants = []
            
            if bold and italic:
                font_variants = [
                    f"{font_name} Bold Italic",
                    f"{font_name}-BoldItalic",
                    f"{font_name}bi",
                ]
            elif bold:
                font_variants = [
                    f"{font_name} Bold",
                    f"{font_name}-Bold",
                    f"{font_name}bd",
                ]
            elif italic:
                font_variants = [
                    f"{font_name} Italic",
                    f"{font_name}-Italic",
                    f"{font_name}i",
                ]
            
            # 先尝试加载变体字体
            for variant in font_variants:
                try:
                    return ImageFont.truetype(variant, font_size)
                except (OSError, IOError):
                    continue
            
            # 如果变体加载失败，尝试原字体
            try:
                return ImageFont.truetype(font_name, font_size)
            except (OSError, IOError):
                pass
        
        # 尝试系统中文字体
        system_fonts = []
        
        if sys.platform.startswith('win'):
            # Windows 系统字体路径
            system_fonts = [
                "C:/Windows/Fonts/msyh.ttc",  # 微软雅黑
                "C:/Windows/Fonts/simhei.ttf",  # 黑体
                "C:/Windows/Fonts/simsun.ttc",  # 宋体
                "C:/Windows/Fonts/arial.ttf",   # Arial
            ]
        elif sys.platform.startswith('linux'):
            # Linux 系统字体路径
            system_fonts = [
                "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",  # 文泉驿微米黑
                "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",    # 文泉驿正黑
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", # DejaVu Sans
                "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", # Liberation Sans
                "/System/Library/Fonts/Arial.ttf",  # macOS Arial
            ]
        
        for font_path in system_fonts:
            try:
                if os.path.exists(font_path):
                    return ImageFont.truetype(font_path, font_size)
            except (OSError, IOError):
                continue
        
        try:
            # 尝试加载默认字体
            return ImageFont.load_default()
        except Exception:
            return None
    
    def calculate_text_position(self, 
                              image_size: Tuple[int, int], 
                              text_size: Tuple[int, int], 
                              position: str,
                              margin: int = 10) -> Tuple[int, int]:
        """计算文本水印位置"""
        img_width, img_height = image_size
        text_width, text_height = text_size
        
        # 九宫格位置映射
        positions = {
            "左上": (margin, margin),
            "中上": ((img_width - text_width) // 2, margin),
            "右上": (img_width - text_width - margin, margin),
            "左中": (margin, (img_height - text_height) // 2),
            "中心": ((img_width - text_width) // 2, (img_height - text_height) // 2),
            "右中": (img_width - text_width - margin, (img_height - text_height) // 2),
            "左下": (margin, img_height - text_height - margin),
            "中下": ((img_width - text_width) // 2, img_height - text_height - margin),
            "右下": (img_width - text_width - margin, img_height - text_height - margin)
        }
        
        return positions.get(position, positions["右下"])
    
    def calculate_text_size(self, text: str, font: ImageFont.FreeTypeFont) -> Tuple[int, int]:
        """计算文本尺寸"""
        if not font:
            # 如果没有字体，使用估算
            return (len(text) * 10, 20)
        
        try:
            # 使用 PIL 的文本尺寸计算
            bbox = font.getbbox(text)
            return (bbox[2] - bbox[0], bbox[3] - bbox[1])
        except Exception:
            # 如果计算失败，使用估算
            return (len(text) * 10, 20)
    
    def apply_text_watermark(self, 
                           image: Image.Image, 
                           text: str,
                           font_name: str = "Arial",
                           font_size: int = None,
                           color: Tuple[int, int, int] = None,
                           opacity: float = None,
                           position: str = "右下",
                           bold: bool = False,
                           italic: bool = False,
                           outline_enabled: bool = False,
                           outline_color: Tuple[int, int, int] = None,
                           outline_width: int = 1) -> Image.Image:
        """应用文本水印到图片"""
        
        if font_size is None:
            font_size = self.default_font_size
        if color is None:
            color = self.default_color
        if opacity is None:
            opacity = self.default_opacity
        
        # 创建图片副本
        watermarked_image = image.copy()
        
        # 如果图片是 RGB 模式，转换为 RGBA 以支持透明度
        if watermarked_image.mode != 'RGBA':
            watermarked_image = watermarked_image.convert('RGBA')
        
        # 创建透明层
        overlay = Image.new('RGBA', watermarked_image.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        # 获取字体（考虑粗体和斜体）
        font = self.get_font(font_name, font_size, bold, italic)
        
        # 应用透明度到颜色
        alpha = int(255 * opacity)
        text_color = (*color, alpha)
        
        # 如果启用斜体且变换工具可用，使用图像变换
        if italic and ITALIC_TRANSFORM_AVAILABLE:
            try:
                from ..utils.text_transform import create_italic_text_image
                
                # 创建斜体文本图像
                italic_text_img = create_italic_text_image(text, font, text_color, slant_angle=15.0)
                
                # 计算位置
                text_size = italic_text_img.size
                text_position = self.calculate_text_position(watermarked_image.size, text_size, position)
                
                # 粘贴斜体文本
                overlay.paste(italic_text_img, text_position, italic_text_img)
                
                # 如果需要粗体，在周围再次粘贴
                if bold:
                    for dx in [-1, 0, 1]:
                        for dy in [-1, 0, 1]:
                            if dx != 0 or dy != 0:
                                overlay.paste(italic_text_img, 
                                            (text_position[0] + dx, text_position[1] + dy), 
                                            italic_text_img)
                
                # 合并透明层到原图
                watermarked_image = Image.alpha_composite(watermarked_image, overlay)
                
                # 转换回原格式
                if image.mode != 'RGBA':
                    watermarked_image = watermarked_image.convert(image.mode)
                
                return watermarked_image
                
            except Exception as e:
                # 如果斜体变换失败，使用普通方式
                pass
        
        # 计算文本尺寸和位置（非斜体或变换失败时）
        text_size = self.calculate_text_size(text, font)
        text_position = self.calculate_text_position(watermarked_image.size, text_size, position)
        
        # 绘制文本
        try:
            # 如果启用描边，先绘制描边
            if outline_enabled and outline_width > 0:
                if outline_color is None:
                    # 默认使用黑色描边
                    outline_color = (0, 0, 0)
                outline_alpha = int(255 * opacity)
                outline_color_with_alpha = (*outline_color, outline_alpha)
                
                # 绘制描边（在多个位置绘制）
                for dx in range(-outline_width, outline_width + 1):
                    for dy in range(-outline_width, outline_width + 1):
                        if dx != 0 or dy != 0:
                            draw.text(
                                (text_position[0] + dx, text_position[1] + dy),
                                text, font=font, fill=outline_color_with_alpha
                            )
            
            # 绘制主文本
            draw.text(text_position, text, font=font, fill=text_color)
            
            # 如果启用粗体，使用多次绘制模拟粗体
            if bold:
                # 在附近位置再次绘制以模拟粗体效果
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        if dx != 0 or dy != 0:
                            draw.text((text_position[0] + dx, text_position[1] + dy), 
                                    text, font=font, fill=text_color)
            
            # 斜体效果说明：
            # PIL/Pillow 不直接支持文本斜体变换
            # 真正的斜体需要：
            # 1. 使用支持斜体的TrueType字体变体（已在get_font中尝试）
            # 2. 或者对整个文本图层进行仿射变换（复杂且性能差）
            # 当前实现依赖于字体本身的斜体支持
            # 如果字体不支持斜体，将显示为普通字体
            
        except Exception as e:
            # 如果绘制失败，使用默认方式
            draw.text(text_position, text, fill=text_color)
        
        # 合并透明层到原图
        watermarked_image = Image.alpha_composite(watermarked_image, overlay)
        
        # 如果原图不是 RGBA，转换回原格式
        if image.mode != 'RGBA':
            watermarked_image = watermarked_image.convert(image.mode)
        
        return watermarked_image
    
    def apply_image_watermark(self, 
                            base_image: Image.Image, 
                            watermark_image: Image.Image,
                            position: str = "右下",
                            opacity: float = None,
                            scale: float = 1.0) -> Image.Image:
        """应用图片水印到基础图片"""
        
        if opacity is None:
            opacity = self.default_opacity
        
        # 创建图片副本
        result_image = base_image.copy()
        
        # 如果基础图片不是 RGBA，转换为 RGBA
        if result_image.mode != 'RGBA':
            result_image = result_image.convert('RGBA')
        
        # 如果水印图片不是 RGBA，转换为 RGBA
        if watermark_image.mode != 'RGBA':
            watermark_image = watermark_image.convert('RGBA')
        
        # 缩放水印图片
        if scale != 1.0:
            original_size = watermark_image.size
            new_size = (int(original_size[0] * scale), int(original_size[1] * scale))
            watermark_image = watermark_image.resize(new_size, Image.Resampling.LANCZOS)
        
        # 应用透明度
        if opacity < 1.0:
            # 创建带透明度的水印
            watermark_with_alpha = Image.new('RGBA', watermark_image.size, (0, 0, 0, 0))
            watermark_array = watermark_image.load()
            alpha_array = watermark_with_alpha.load()
            
            for x in range(watermark_image.width):
                for y in range(watermark_image.height):
                    r, g, b, a = watermark_array[x, y]
                    new_alpha = int(a * opacity)
                    alpha_array[x, y] = (r, g, b, new_alpha)
            
            watermark_image = watermark_with_alpha
        
        # 计算水印位置
        base_width, base_height = result_image.size
        watermark_width, watermark_height = watermark_image.size
        
        # 九宫格位置映射
        positions = {
            "左上": (0, 0),
            "中上": ((base_width - watermark_width) // 2, 0),
            "右上": (base_width - watermark_width, 0),
            "左中": (0, (base_height - watermark_height) // 2),
            "中心": ((base_width - watermark_width) // 2, (base_height - watermark_height) // 2),
            "右中": (base_width - watermark_width, (base_height - watermark_height) // 2),
            "左下": (0, base_height - watermark_height),
            "中下": ((base_width - watermark_width) // 2, base_height - watermark_height),
            "右下": (base_width - watermark_width, base_height - watermark_height)
        }
        
        watermark_position = positions.get(position, positions["右下"])
        
        # 确保水印不超出边界
        x, y = watermark_position
        x = max(0, min(x, base_width - watermark_width))
        y = max(0, min(y, base_height - watermark_height))
        
        # 粘贴水印
        result_image.paste(watermark_image, (x, y), watermark_image)
        
        # 如果原图不是 RGBA，转换回原格式
        if base_image.mode != 'RGBA':
            result_image = result_image.convert(base_image.mode)
        
        return result_image
    
    def rotate_watermark(self, watermark_image: Image.Image, angle: float) -> Image.Image:
        """旋转水印图片"""
        if angle == 0:
            return watermark_image
        
        # 旋转图片，保持透明度
        rotated = watermark_image.rotate(angle, expand=True, fillcolor=(0, 0, 0, 0))
        return rotated
    
    def flip_watermark(self, watermark_image: Image.Image, horizontal: bool = True) -> Image.Image:
        """翻转水印图片"""
        if horizontal:
            return watermark_image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        else:
            return watermark_image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

