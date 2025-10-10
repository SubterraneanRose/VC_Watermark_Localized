#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主窗口类
Main Window Class

应用程序的主界面框架
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
from pathlib import Path
from typing import List, Optional

from ..core.config_manager import ConfigManager
from ..core.watermark_engine import WatermarkEngine
from ..core.template_manager import TemplateManager
from ..utils.logger import setup_logger
from ..utils.image_utils import ImageUtils
from .template_dialog import TemplateDialog, SaveTemplateDialog


class MainWindow:
    """主窗口类"""
    
    def __init__(self, config_manager: ConfigManager):
        """初始化主窗口"""
        self.config_manager = config_manager
        self.logger = setup_logger()
        self.watermark_engine = WatermarkEngine()
        self.template_manager = TemplateManager()
        
        # 创建默认模板
        self.template_manager.create_default_templates()
        
        # 创建主窗口
        self.root = tk.Tk()
        self.setup_window()
        
        # 初始化变量
        self.image_list: List[str] = []
        self.current_image: Optional[str] = None
        self.preview_image: Optional[Image.Image] = None
        self.original_image: Optional[Image.Image] = None
        
        # 创建界面
        self.create_menu()
        self.create_toolbar()
        self.create_main_content()
        self.create_status_bar()
        
        self.logger.info("主窗口初始化完成")
    
    def setup_window(self):
        """设置主窗口属性"""
        self.root.title("水印处理本地应用 v1.0.0")
        self.root.geometry("1200x800")
        self.root.minsize(800, 600)
        
        # 设置窗口图标（如果有的话）
        # self.root.iconbitmap("assets/icons/app.ico")
        
        # 设置中文字体支持
        self.setup_fonts()
        
        # 设置关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_fonts(self):
        """设置字体支持"""
        try:
            import platform
            import tkinter.font as tkFont
            
            # 获取可用字体列表
            available_fonts = list(tkFont.families())
            
            # 根据系统选择字体
            if platform.system() == "Windows":
                # Windows 系统字体设置
                preferred_fonts = ["Microsoft YaHei", "SimHei", "Arial"]
            elif platform.system() == "Darwin":  # macOS
                preferred_fonts = ["PingFang SC", "Arial", "Helvetica"]
            else:  # Linux
                preferred_fonts = ["Ubuntu", "DejaVu Sans", "Liberation Sans"]
            
            # 选择第一个可用的字体
            selected_font = "TkDefaultFont"
            for font in preferred_fonts:
                if font in available_fonts:
                    selected_font = font
                    break
            
            # 设置默认字体
            tkFont.nametofont("TkDefaultFont").configure(family=selected_font, size=9)
            tkFont.nametofont("TkTextFont").configure(family=selected_font, size=9)
            tkFont.nametofont("TkFixedFont").configure(family=selected_font, size=9)
            tkFont.nametofont("TkMenuFont").configure(family=selected_font, size=9)
            tkFont.nametofont("TkCaptionFont").configure(family=selected_font, size=9)
            
            self.logger.info(f"使用字体: {selected_font}")
            
        except Exception as e:
            self.logger.warning(f"字体设置失败: {e}")
            # 如果字体设置失败，使用系统默认字体
    
    def create_menu(self):
        """创建菜单栏"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="导入图片", command=self.import_images)
        file_menu.add_command(label="导入文件夹", command=self.import_folder)
        file_menu.add_separator()
        file_menu.add_command(label="导出图片", command=self.export_images)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.on_closing)
        
        # 编辑菜单
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="编辑", menu=edit_menu)
        edit_menu.add_command(label="清除列表", command=self.clear_image_list)
        
        # 视图菜单
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="视图", menu=view_menu)
        view_menu.add_command(label="重置布局", command=self.reset_layout)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="关于", command=self.show_about)
    
    def create_toolbar(self):
        """创建工具栏"""
        toolbar = ttk.Frame(self.root)
        toolbar.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        
        # 导入按钮
        ttk.Button(toolbar, text="导入图片", command=self.import_images).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="导入文件夹", command=self.import_folder).pack(side=tk.LEFT, padx=2)
        
        # 分隔符
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        # 导出按钮
        ttk.Button(toolbar, text="导出图片", command=self.export_images).pack(side=tk.LEFT, padx=2)
        
        # 分隔符
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        # 模板管理
        ttk.Button(toolbar, text="模板管理", command=self.open_template_manager).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="保存模板", command=self.save_as_template).pack(side=tk.LEFT, padx=2)
        
        # 分隔符
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        # 其他工具
        ttk.Button(toolbar, text="清除列表", command=self.clear_image_list).pack(side=tk.LEFT, padx=2)
    
    def create_main_content(self):
        """创建主要内容区域"""
        # 创建主框架
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 左侧：图片列表
        left_frame = ttk.LabelFrame(main_frame, text="图片列表")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # 图片列表
        self.image_listbox = tk.Listbox(left_frame)
        self.image_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.image_listbox.bind('<<ListboxSelect>>', self.on_image_select)
        
        # 启用拖拽导入
        self.setup_drag_drop(left_frame)
        
        # 右侧：预览和设置
        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # 预览区域
        preview_frame = ttk.LabelFrame(right_frame, text="预览")
        preview_frame.pack(fill=tk.BOTH, expand=True, padx=(0, 0), pady=(0, 5))
        
        self.preview_label = ttk.Label(preview_frame, text="请选择图片进行预览", 
                                     anchor=tk.CENTER)
        self.preview_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 设置区域
        settings_frame = ttk.LabelFrame(right_frame, text="水印设置")
        settings_frame.pack(fill=tk.X, padx=(0, 0))
        
        self.create_watermark_settings(settings_frame)
    
    def create_watermark_settings(self, parent):
        """创建水印设置面板"""
        # 文本水印设置
        ttk.Label(parent, text="文本水印:").pack(anchor=tk.W, padx=5, pady=(5, 0))
        
        text_frame = ttk.Frame(parent)
        text_frame.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Label(text_frame, text="文本:").pack(side=tk.LEFT)
        self.watermark_text = tk.StringVar(value="水印")
        ttk.Entry(text_frame, textvariable=self.watermark_text, width=20).pack(side=tk.LEFT, padx=(5, 0))
        
        # 字体设置
        ttk.Label(parent, text="字体:").pack(anchor=tk.W, padx=5, pady=(10, 0))
        
        font_frame = ttk.Frame(parent)
        font_frame.pack(fill=tk.X, padx=5, pady=2)
        
        # 获取系统字体
        available_fonts = self.watermark_engine.get_system_fonts()
        self.font_var = tk.StringVar(value=available_fonts[0] if available_fonts else "Arial")
        font_combo = ttk.Combobox(font_frame, textvariable=self.font_var,
                                  values=available_fonts, state="readonly", width=15)
        font_combo.pack(side=tk.LEFT)
        
        # 字号
        ttk.Label(font_frame, text="字号:").pack(side=tk.LEFT, padx=(10, 5))
        self.fontsize_var = tk.IntVar(value=24)
        fontsize_spin = ttk.Spinbox(font_frame, from_=8, to=200, 
                                    textvariable=self.fontsize_var, width=8)
        fontsize_spin.pack(side=tk.LEFT)
        
        # 绑定字体变化事件
        self.font_var.trace('w', self.on_watermark_change)
        self.fontsize_var.trace('w', self.on_watermark_change)
        
        # 透明度设置
        ttk.Label(parent, text="透明度:").pack(anchor=tk.W, padx=5, pady=(10, 0))
        
        opacity_frame = ttk.Frame(parent)
        opacity_frame.pack(fill=tk.X, padx=5, pady=2)
        
        self.opacity_var = tk.IntVar(value=70)
        self.opacity_scale = ttk.Scale(opacity_frame, from_=0, to=100, 
                                     variable=self.opacity_var, orient=tk.HORIZONTAL)
        self.opacity_scale.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.opacity_label = ttk.Label(opacity_frame, text="70%")
        self.opacity_label.pack(side=tk.RIGHT, padx=(5, 0))
        
        # 绑定透明度变化事件
        self.opacity_var.trace('w', self.on_watermark_change)
        
        # 绑定文本变化事件
        self.watermark_text.trace('w', self.on_watermark_change)
        
        # 位置设置
        ttk.Label(parent, text="位置:").pack(anchor=tk.W, padx=5, pady=(10, 0))
        
        position_frame = ttk.Frame(parent)
        position_frame.pack(fill=tk.X, padx=5, pady=2)
        
        positions = ["左上", "中上", "右上", "左中", "中心", "右中", "左下", "中下", "右下"]
        self.position_var = tk.StringVar(value="右下")
        position_combo = ttk.Combobox(position_frame, textvariable=self.position_var, 
                                    values=positions, state="readonly", width=15)
        position_combo.pack(side=tk.LEFT)
        
        # 绑定位置变化事件
        self.position_var.trace('w', self.on_watermark_change)
        
        # 导出设置
        ttk.Label(parent, text="导出设置:").pack(anchor=tk.W, padx=5, pady=(15, 0))
        
        # 命名规则
        naming_frame = ttk.LabelFrame(parent, text="文件命名规则", padding="5")
        naming_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # 命名模式选择
        self.naming_mode_var = tk.StringVar(value="suffix")
        ttk.Radiobutton(naming_frame, text="保留原文件名", 
                       variable=self.naming_mode_var, value="original").pack(anchor=tk.W)
        ttk.Radiobutton(naming_frame, text="添加前缀", 
                       variable=self.naming_mode_var, value="prefix").pack(anchor=tk.W)
        ttk.Radiobutton(naming_frame, text="添加后缀", 
                       variable=self.naming_mode_var, value="suffix").pack(anchor=tk.W)
        
        # 前缀输入
        prefix_frame = ttk.Frame(naming_frame)
        prefix_frame.pack(fill=tk.X, pady=2)
        ttk.Label(prefix_frame, text="前缀:").pack(side=tk.LEFT)
        self.prefix_var = tk.StringVar(value="wm_")
        ttk.Entry(prefix_frame, textvariable=self.prefix_var, width=15).pack(side=tk.LEFT, padx=(5, 0))
        
        # 后缀输入
        suffix_frame = ttk.Frame(naming_frame)
        suffix_frame.pack(fill=tk.X, pady=2)
        ttk.Label(suffix_frame, text="后缀:").pack(side=tk.LEFT)
        self.suffix_var = tk.StringVar(value="_watermarked")
        ttk.Entry(suffix_frame, textvariable=self.suffix_var, width=15).pack(side=tk.LEFT, padx=(5, 0))
    
    def setup_drag_drop(self, widget):
        """设置拖拽导入功能"""
        try:
            # 尝试使用 tkinterdnd2
            from tkinterdnd2 import DND_FILES
            
            # 绑定拖拽事件
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind('<<Drop>>', self.on_drop)
            
            self.logger.info("拖拽功能已启用 (tkinterdnd2)")
            
        except ImportError:
            # tkinterdnd2 未安装，添加提示信息
            self.logger.warning("tkinterdnd2 未安装，拖拽功能不可用")
            self.add_drag_drop_hint(widget)
        except Exception as e:
            self.logger.warning(f"拖拽功能设置失败: {e}")
            self.add_drag_drop_hint(widget)
    
    def add_drag_drop_hint(self, widget):
        """添加拖拽提示（当 tkinterdnd2 不可用时）"""
        # 在图片列表上方添加提示
        hint_label = ttk.Label(widget, 
            text="💡 提示: 请使用工具栏按钮导入图片\n（拖拽功能需要安装 tkinterdnd2）",
            foreground="gray", font=("Arial", 8))
        hint_label.pack(side=tk.BOTTOM, pady=5)
    
    def on_drop(self, event):
        """处理拖拽文件事件"""
        try:
            # 获取拖拽的文件列表
            files = self.root.tk.splitlist(event.data)
            
            valid_files = []
            for file_path in files:
                file_path = file_path.strip('{}')  # 移除可能的大括号
                path = Path(file_path)
                
                if path.is_file() and ImageUtils.is_supported_format(path):
                    valid_files.append(str(path))
                elif path.is_dir():
                    # 如果是文件夹，获取其中的图片
                    folder_images = ImageUtils.get_image_files(path)
                    valid_files.extend([str(f) for f in folder_images])
            
            if valid_files:
                self.add_images_to_list(valid_files)
                self.update_status(f"拖拽导入了 {len(valid_files)} 张图片")
            else:
                messagebox.showwarning("警告", "没有找到支持的图片格式")
                
        except Exception as e:
            self.logger.error(f"拖拽导入失败: {e}")
            messagebox.showerror("错误", f"拖拽导入失败: {e}")
    
    def create_status_bar(self):
        """创建状态栏"""
        self.status_bar = ttk.Frame(self.root)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_label = ttk.Label(self.status_bar, text="就绪")
        self.status_label.pack(side=tk.LEFT, padx=5)
        
        # 图片计数
        self.count_label = ttk.Label(self.status_bar, text="图片数量: 0")
        self.count_label.pack(side=tk.RIGHT, padx=5)
    
    def import_images(self):
        """导入图片"""
        filetypes = [
            ("图片文件", "*.jpg *.jpeg *.png *.bmp *.tiff"),
            ("JPEG 文件", "*.jpg *.jpeg"),
            ("PNG 文件", "*.png"),
            ("所有文件", "*.*")
        ]
        
        files = filedialog.askopenfilenames(
            title="选择图片文件",
            filetypes=filetypes
        )
        
        if files:
            self.add_images_to_list(files)
            self.update_status(f"导入了 {len(files)} 张图片")
    
    def import_folder(self):
        """导入文件夹"""
        folder = filedialog.askdirectory(title="选择图片文件夹")
        
        if folder:
            folder_path = Path(folder)
            supported_formats = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
            
            image_files = []
            for file_path in folder_path.iterdir():
                if file_path.is_file() and file_path.suffix.lower() in supported_formats:
                    image_files.append(str(file_path))
            
            if image_files:
                self.add_images_to_list(image_files)
                self.update_status(f"从文件夹导入了 {len(image_files)} 张图片")
            else:
                messagebox.showwarning("警告", "所选文件夹中没有找到支持的图片格式")
    
    def add_images_to_list(self, files: List[str]):
        """添加图片到列表"""
        for file_path in files:
            if file_path not in self.image_list:
                self.image_list.append(file_path)
                filename = Path(file_path).name
                self.image_listbox.insert(tk.END, filename)
        
        self.update_image_count()
    
    def clear_image_list(self):
        """清除图片列表"""
        if self.image_list:
            result = messagebox.askyesno("确认", "确定要清除所有图片吗？")
            if result:
                self.image_list.clear()
                self.image_listbox.delete(0, tk.END)
                self.current_image = None
                self.preview_label.config(image="", text="请选择图片进行预览")
                self.update_image_count()
                self.update_status("图片列表已清除")
    
    def on_image_select(self, event):
        """图片选择事件"""
        selection = self.image_listbox.curselection()
        if selection:
            index = selection[0]
            if 0 <= index < len(self.image_list):
                self.current_image = self.image_list[index]
                self.load_preview_image()
    
    def load_preview_image(self):
        """加载预览图片"""
        if not self.current_image:
            return
        
        try:
            # 加载原始图片
            self.original_image = Image.open(self.current_image)
            
            # 应用水印并生成预览
            self.update_watermark_preview()
            
            self.update_status(f"预览: {Path(self.current_image).name}")
            
        except Exception as e:
            self.logger.error(f"加载预览图片失败: {e}")
            messagebox.showerror("错误", f"无法加载图片: {e}")
    
    def update_watermark_preview(self):
        """更新水印预览"""
        if not self.original_image:
            return
        
        try:
            # 获取水印设置
            watermark_text = self.watermark_text.get()
            opacity = self.opacity_var.get() / 100.0
            position = self.position_var.get()
            font_name = self.font_var.get() if hasattr(self, 'font_var') else 'Arial'
            font_size = self.fontsize_var.get() if hasattr(self, 'fontsize_var') else 24
            
            # 应用文本水印
            watermarked_image = self.original_image.copy()
            if watermark_text.strip():
                watermarked_image = self.watermark_engine.apply_text_watermark(
                    watermarked_image,
                    text=watermark_text,
                    font_name=font_name,
                    font_size=font_size,
                    opacity=opacity,
                    position=position
                )
            
            # 计算缩放比例，保持宽高比
            max_size = 400
            width, height = watermarked_image.size
            
            if width > height:
                new_width = max_size
                new_height = int(height * max_size / width)
            else:
                new_height = max_size
                new_width = int(width * max_size / height)
            
            # 缩放图片用于预览
            preview_image = watermarked_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # 转换为 PhotoImage
            self.preview_image = ImageTk.PhotoImage(preview_image)
            
            # 显示预览
            self.preview_label.config(image=self.preview_image, text="")
            
        except Exception as e:
            self.logger.error(f"更新水印预览失败: {e}")
            # 如果水印预览失败，显示原始图片
            try:
                max_size = 400
                width, height = self.original_image.size
                
                if width > height:
                    new_width = max_size
                    new_height = int(height * max_size / width)
                else:
                    new_height = max_size
                    new_width = int(width * max_size / height)
                
                preview_image = self.original_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
                self.preview_image = ImageTk.PhotoImage(preview_image)
                self.preview_label.config(image=self.preview_image, text="")
                
            except Exception:
                self.preview_label.config(image="", text="预览加载失败")
    
    def export_images(self):
        """导出图片"""
        if not self.image_list:
            messagebox.showwarning("警告", "请先导入图片")
            return
        
        # 选择输出文件夹
        output_dir = filedialog.askdirectory(title="选择输出文件夹")
        if not output_dir:
            return
        
        # 检查是否导出到原文件夹（防止覆盖）
        output_path = Path(output_dir)
        for image_path in self.image_list:
            input_path = Path(image_path).parent
            if output_path.resolve() == input_path.resolve():
                result = messagebox.askyesno("警告", 
                    "检测到输出目录与部分源文件在同一目录，可能会覆盖原图。\n\n是否继续？")
                if not result:
                    return
                break
        
        try:
            self.update_status("正在导出图片...")
            
            # 获取水印设置
            watermark_text = self.watermark_text.get()
            opacity = self.opacity_var.get() / 100.0
            position = self.position_var.get()
            font_name = self.font_var.get() if hasattr(self, 'font_var') else 'Arial'
            font_size = self.fontsize_var.get() if hasattr(self, 'fontsize_var') else 24
            
            success_count = 0
            total_count = len(self.image_list)
            
            for i, image_path in enumerate(self.image_list):
                try:
                    # 加载原始图片
                    original_image = Image.open(image_path)
                    
                    # 应用水印
                    if watermark_text.strip():
                        watermarked_image = self.watermark_engine.apply_text_watermark(
                            original_image,
                            text=watermark_text,
                            font_name=font_name,
                            font_size=font_size,
                            opacity=opacity,
                            position=position
                        )
                    else:
                        watermarked_image = original_image
                    
                    # 根据命名规则生成输出文件名
                    naming_mode = self.naming_mode_var.get()
                    
                    if naming_mode == "original":
                        # 保留原文件名
                        prefix = ""
                        suffix = ""
                    elif naming_mode == "prefix":
                        # 使用前缀
                        prefix = self.prefix_var.get()
                        suffix = ""
                    else:  # suffix
                        # 使用后缀
                        prefix = ""
                        suffix = self.suffix_var.get()
                    
                    output_path = ImageUtils.generate_output_filename(
                        image_path, output_dir, prefix=prefix, suffix=suffix
                    )
                    
                    # 保存图片
                    if ImageUtils.save_image(watermarked_image, output_path):
                        success_count += 1
                        self.logger.info(f"成功导出: {output_path}")
                    else:
                        self.logger.error(f"导出失败: {output_path}")
                    
                    # 更新进度
                    progress = (i + 1) / total_count * 100
                    self.update_status(f"导出进度: {progress:.1f}% ({i + 1}/{total_count})")
                    
                except Exception as e:
                    self.logger.error(f"处理图片失败 {image_path}: {e}")
                    continue
            
            # 显示结果
            if success_count == total_count:
                messagebox.showinfo("成功", f"成功导出 {success_count} 张图片到 {output_dir}")
                self.update_status(f"导出完成: {success_count} 张图片")
            elif success_count > 0:
                messagebox.showwarning("部分成功", 
                    f"成功导出 {success_count}/{total_count} 张图片到 {output_dir}")
                self.update_status(f"部分导出完成: {success_count}/{total_count} 张图片")
            else:
                messagebox.showerror("失败", "所有图片导出失败，请检查输出路径和权限")
                self.update_status("导出失败")
                
        except Exception as e:
            self.logger.error(f"导出过程出错: {e}")
            messagebox.showerror("错误", f"导出过程出错: {e}")
            self.update_status("导出失败")
    
    def on_watermark_change(self, *args):
        """水印设置变化事件"""
        # 更新透明度标签
        opacity = self.opacity_var.get()
        self.opacity_label.config(text=f"{opacity}%")
        
        # 更新预览
        self.update_watermark_preview()
    
    def update_status(self, message: str):
        """更新状态栏"""
        self.status_label.config(text=message)
        self.root.update_idletasks()
    
    def update_image_count(self):
        """更新图片计数"""
        count = len(self.image_list)
        self.count_label.config(text=f"图片数量: {count}")
    
    def reset_layout(self):
        """重置布局"""
        self.root.geometry("1200x800")
        self.update_status("布局已重置")
    
    def show_about(self):
        """显示关于对话框"""
        about_text = """水印处理本地应用 v1.0.0

一个基于 Python 开发的本地水印处理应用，
支持批量添加文本和图片水印。

开发者: GrayParrot116
邮箱: 571125369@qq.com

© 2025 All Rights Reserved"""
        
        messagebox.showinfo("关于", about_text)
    
    def on_closing(self):
        """窗口关闭事件"""
        # 保存配置
        self.config_manager.save_config()
        
        # 关闭窗口
        self.root.destroy()
    
    def open_template_manager(self):
        """打开模板管理器"""
        dialog = TemplateDialog(self.root, self.template_manager, 
                               on_load_callback=self.load_template_settings)
    
    def save_as_template(self):
        """保存当前设置为模板"""
        # 获取当前设置
        current_settings = {
            'text': self.watermark_text.get(),
            'opacity': self.opacity_var.get() / 100.0,
            'position': self.position_var.get(),
            'font_name': self.font_var.get() if hasattr(self, 'font_var') else 'Arial',
            'font_size': self.fontsize_var.get() if hasattr(self, 'fontsize_var') else 24,
            'color': (255, 255, 255)
        }
        
        dialog = SaveTemplateDialog(self.root, self.template_manager, current_settings)
        self.root.wait_window(dialog)
        
        if dialog.result:
            messagebox.showinfo("成功", f"模板 '{dialog.result}' 已保存")
    
    def load_template_settings(self, settings: dict):
        """加载模板设置"""
        try:
            # 应用模板设置
            if 'text' in settings:
                self.watermark_text.set(settings['text'])
            
            if 'opacity' in settings:
                opacity = int(settings['opacity'] * 100)
                self.opacity_var.set(opacity)
            
            if 'position' in settings:
                self.position_var.set(settings['position'])
            
            if 'font_name' in settings and hasattr(self, 'font_var'):
                self.font_var.set(settings['font_name'])
            
            if 'font_size' in settings and hasattr(self, 'fontsize_var'):
                self.fontsize_var.set(settings['font_size'])
            
            # 更新预览
            self.update_watermark_preview()
            
            self.logger.info("模板设置已加载")
            
        except Exception as e:
            self.logger.error(f"加载模板设置失败: {e}")
            messagebox.showerror("错误", f"加载模板设置失败: {e}")
    
    def run(self):
        """运行应用程序"""
        self.logger.info("启动应用程序")
        self.root.mainloop()
