#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模板管理对话框
Template Management Dialog

提供模板管理的图形界面
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
from typing import Optional, Callable

from ..core.template_manager import TemplateManager


class TemplateDialog(tk.Toplevel):
    """模板管理对话框类"""
    
    def __init__(self, parent, template_manager: TemplateManager, 
                 on_load_callback: Optional[Callable] = None):
        """初始化对话框"""
        super().__init__(parent)
        
        self.template_manager = template_manager
        self.on_load_callback = on_load_callback
        
        self.title("模板管理")
        self.geometry("600x400")
        self.resizable(True, True)
        
        # 设置为模态对话框
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
        self.refresh_template_list()
        
        # 居中显示
        self.center_window()
    
    def center_window(self):
        """居中显示窗口"""
        self.update_idletasks()
        
        # 获取屏幕尺寸
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        # 获取窗口尺寸
        window_width = self.winfo_width()
        window_height = self.winfo_height()
        
        # 计算居中位置
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.geometry(f"+{x}+{y}")
    
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 顶部标签
        title_label = ttk.Label(main_frame, text="水印模板管理", 
                              font=("Arial", 14, "bold"))
        title_label.pack(pady=(0, 10))
        
        # 模板列表框架
        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建列表和滚动条
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.template_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set,
                                          font=("Arial", 10))
        self.template_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.template_listbox.bind('<<ListboxSelect>>', self.on_template_select)
        self.template_listbox.bind('<Double-Button-1>', self.on_load_template)
        
        scrollbar.config(command=self.template_listbox.yview)
        
        # 模板信息框架
        info_frame = ttk.LabelFrame(main_frame, text="模板信息", padding="5")
        info_frame.pack(fill=tk.X, pady=10)
        
        self.info_text = tk.Text(info_frame, height=6, wrap=tk.WORD, 
                                font=("Arial", 9))
        self.info_text.pack(fill=tk.BOTH, expand=True)
        self.info_text.config(state=tk.DISABLED)
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(5, 0))
        
        # 左侧按钮
        left_buttons = ttk.Frame(button_frame)
        left_buttons.pack(side=tk.LEFT)
        
        ttk.Button(left_buttons, text="加载", command=self.on_load_template,
                 width=10).pack(side=tk.LEFT, padx=2)
        ttk.Button(left_buttons, text="删除", command=self.on_delete_template,
                 width=10).pack(side=tk.LEFT, padx=2)
        ttk.Button(left_buttons, text="重命名", command=self.on_rename_template,
                 width=10).pack(side=tk.LEFT, padx=2)
        
        # 右侧按钮
        right_buttons = ttk.Frame(button_frame)
        right_buttons.pack(side=tk.RIGHT)
        
        ttk.Button(right_buttons, text="导出", command=self.on_export_template,
                 width=10).pack(side=tk.LEFT, padx=2)
        ttk.Button(right_buttons, text="导入", command=self.on_import_template,
                 width=10).pack(side=tk.LEFT, padx=2)
        ttk.Button(right_buttons, text="关闭", command=self.destroy,
                 width=10).pack(side=tk.LEFT, padx=2)
    
    def refresh_template_list(self):
        """刷新模板列表"""
        self.template_listbox.delete(0, tk.END)
        
        templates = self.template_manager.get_template_list()
        for template_name in sorted(templates):
            self.template_listbox.insert(tk.END, template_name)
        
        # 清空信息显示
        self.update_info_text("")
    
    def on_template_select(self, event=None):
        """模板选择事件"""
        selection = self.template_listbox.curselection()
        if not selection:
            self.update_info_text("")
            return
        
        template_name = self.template_listbox.get(selection[0])
        template_info = self.template_manager.get_template_info(template_name)
        
        if template_info:
            info_text = f"模板名称: {template_info['name']}\n"
            info_text += f"创建时间: {template_info['created_at']}\n"
            info_text += f"修改时间: {template_info['modified_at']}\n\n"
            info_text += "设置:\n"
            
            settings = template_info['settings']
            for key, value in settings.items():
                info_text += f"  {key}: {value}\n"
            
            self.update_info_text(info_text)
    
    def update_info_text(self, text: str):
        """更新信息文本"""
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(1.0, text)
        self.info_text.config(state=tk.DISABLED)
    
    def on_load_template(self, event=None):
        """加载模板"""
        selection = self.template_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择一个模板")
            return
        
        template_name = self.template_listbox.get(selection[0])
        settings = self.template_manager.load_template(template_name)
        
        if settings and self.on_load_callback:
            self.on_load_callback(settings)
            messagebox.showinfo("成功", f"已加载模板: {template_name}")
            self.destroy()
    
    def on_delete_template(self):
        """删除模板"""
        selection = self.template_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择一个模板")
            return
        
        template_name = self.template_listbox.get(selection[0])
        
        result = messagebox.askyesno("确认", f"确定要删除模板 '{template_name}' 吗？")
        if result:
            if self.template_manager.delete_template(template_name):
                messagebox.showinfo("成功", "模板已删除")
                self.refresh_template_list()
            else:
                messagebox.showerror("错误", "删除模板失败")
    
    def on_rename_template(self):
        """重命名模板"""
        selection = self.template_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择一个模板")
            return
        
        old_name = self.template_listbox.get(selection[0])
        
        new_name = simpledialog.askstring("重命名", "请输入新的模板名称:", 
                                         initialvalue=old_name, parent=self)
        
        if new_name and new_name != old_name:
            if self.template_manager.rename_template(old_name, new_name):
                messagebox.showinfo("成功", "模板已重命名")
                self.refresh_template_list()
            else:
                messagebox.showerror("错误", "重命名失败，可能模板名已存在")
    
    def on_export_template(self):
        """导出模板"""
        selection = self.template_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择一个模板")
            return
        
        template_name = self.template_listbox.get(selection[0])
        
        file_path = filedialog.asksaveasfilename(
            title="导出模板",
            defaultextension=".json",
            filetypes=[("JSON 文件", "*.json"), ("所有文件", "*.*")],
            initialfile=f"{template_name}.json"
        )
        
        if file_path:
            if self.template_manager.export_template(template_name, file_path):
                messagebox.showinfo("成功", f"模板已导出到: {file_path}")
            else:
                messagebox.showerror("错误", "导出模板失败")
    
    def on_import_template(self):
        """导入模板"""
        file_path = filedialog.askopenfilename(
            title="导入模板",
            filetypes=[("JSON 文件", "*.json"), ("所有文件", "*.*")]
        )
        
        if file_path:
            if self.template_manager.import_template(file_path):
                messagebox.showinfo("成功", "模板已导入")
                self.refresh_template_list()
            else:
                messagebox.showerror("错误", "导入模板失败")


class SaveTemplateDialog(tk.Toplevel):
    """保存模板对话框"""
    
    def __init__(self, parent, template_manager: TemplateManager, 
                 current_settings: dict):
        """初始化对话框"""
        super().__init__(parent)
        
        self.template_manager = template_manager
        self.current_settings = current_settings
        self.result = None
        
        self.title("保存模板")
        self.geometry("400x200")
        self.resizable(False, False)
        
        # 设置为模态对话框
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
        
        # 居中显示
        self.center_window()
    
    def center_window(self):
        """居中显示窗口"""
        self.update_idletasks()
        
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        window_width = self.winfo_width()
        window_height = self.winfo_height()
        
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.geometry(f"+{x}+{y}")
    
    def create_widgets(self):
        """创建界面组件"""
        main_frame = ttk.Frame(self, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = ttk.Label(main_frame, text="保存当前设置为模板", 
                              font=("Arial", 12, "bold"))
        title_label.pack(pady=(0, 20))
        
        # 模板名称输入
        name_frame = ttk.Frame(main_frame)
        name_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(name_frame, text="模板名称:").pack(side=tk.LEFT, padx=(0, 10))
        
        self.name_var = tk.StringVar()
        name_entry = ttk.Entry(name_frame, textvariable=self.name_var, width=30)
        name_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        name_entry.focus()
        
        # 按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="保存", command=self.on_save,
                 width=12).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="取消", command=self.on_cancel,
                 width=12).pack(side=tk.RIGHT)
    
    def on_save(self):
        """保存模板"""
        template_name = self.name_var.get().strip()
        
        if not template_name:
            messagebox.showwarning("警告", "请输入模板名称")
            return
        
        # 检查模板是否已存在
        if template_name in self.template_manager.get_template_list():
            result = messagebox.askyesno("确认", 
                f"模板 '{template_name}' 已存在，是否覆盖？")
            if not result:
                return
        
        # 保存模板
        if self.template_manager.save_template(template_name, self.current_settings):
            self.result = template_name
            self.destroy()
        else:
            messagebox.showerror("错误", "保存模板失败")
    
    def on_cancel(self):
        """取消"""
        self.result = None
        self.destroy()

