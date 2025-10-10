#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文本变换工具
Text Transform Utilities

提供文本斜体变换等高级功能
"""

from PIL import Image, ImageDraw, ImageFont
import math


def create_italic_text_image(text: str, font: ImageFont.FreeTypeFont, 
                             color: tuple, slant_angle: float = 15.0) -> Image.Image:
    """创建斜体文本图像
    
    Args:
        text: 文本内容
        font: 字体对象
        color: 颜色 (R, G, B, A)
        slant_angle: 倾斜角度（度），默认15度
    
    Returns:
        斜体文本图像（RGBA模式）
    """
    try:
        # 获取文本边界框
        bbox = font.getbbox(text)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # 计算倾斜后需要的额外宽度
        slant_offset = int(text_height * math.tan(math.radians(slant_angle)))
        
        # 创建足够大的临时图像
        temp_width = text_width + slant_offset + 20
        temp_height = text_height + 20
        temp_image = Image.new('RGBA', (temp_width, temp_height), (0, 0, 0, 0))
        
        # 绘制文本
        draw = ImageDraw.Draw(temp_image)
        draw.text((10, 10), text, font=font, fill=color)
        
        # 应用仿射变换实现斜体
        # 变换矩阵: [1, tan(θ), 0, 0, 1, 0]
        slant_factor = math.tan(math.radians(slant_angle))
        
        # 使用 transform 进行倾斜
        slanted_image = temp_image.transform(
            (temp_width, temp_height),
            Image.Transform.AFFINE,
            (1, -slant_factor, slant_offset, 0, 1, 0),
            Image.Resampling.BILINEAR
        )
        
        # 裁剪到实际内容
        bbox = slanted_image.getbbox()
        if bbox:
            slanted_image = slanted_image.crop(bbox)
        
        return slanted_image
        
    except Exception as e:
        # 如果变换失败，返回普通文本
        temp_image = Image.new('RGBA', (text_width + 20, text_height + 20), (0, 0, 0, 0))
        draw = ImageDraw.Draw(temp_image)
        draw.text((10, 10), text, font=font, fill=color)
        return temp_image

