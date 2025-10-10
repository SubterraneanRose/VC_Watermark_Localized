# 构建和打包说明
# Build and Package Guide

## 🎯 目标

将 Python 应用打包为独立的 Windows 可执行文件（.exe），无需 Python 环境即可运行。

---

## 📋 前置要求

### 必需软件
- Python 3.8+
- PyInstaller 6.0+

### 安装 PyInstaller
```bash
pip install pyinstaller
```

---

## 🚀 快速打包

### 方法 1：使用自动化脚本（推荐）
```bash
python build.py
```

这个脚本会自动：
1. 清理之前的构建文件
2. 检查依赖
3. 使用 build.spec 配置打包
4. 验证输出文件

### 方法 2：使用 spec 文件
```bash
pyinstaller build.spec --clean --noconfirm
```

### 方法 3：命令行直接打包
```bash
pyinstaller --onefile --windowed \
    --name=WatermarkApp \
    --icon=assets/icons/app.ico \
    --add-data="assets:assets" \
    --hidden-import=PIL._tkinter_finder \
    main.py
```

---

## 📁 输出文件

打包完成后，文件位于：

```
dist/
└── WatermarkApp.exe  # 独立可执行文件
```

---

## 🔧 打包配置说明

### build.spec 关键配置

```python
# 主程序入口
Analysis(['main.py'])

# 包含的资源文件
datas=[('assets', 'assets')]

# 隐藏导入（防止遗漏）
hiddenimports=['PIL._tkinter_finder', 'tkinter', ...]

# 排除的模块（减小文件大小）
excludes=['pytest', 'pytest-cov', ...]

# EXE 配置
EXE(
    name='WatermarkApp',
    console=False,        # 无控制台窗口
    icon='assets/icons/app.ico',
    upx=True,            # 使用UPX压缩
)
```

---

## 🧪 测试打包文件

### 在开发机上测试
```bash
cd dist
./WatermarkApp.exe
```

### 在干净环境测试
1. 复制 `WatermarkApp.exe` 到没有 Python 的电脑
2. 双击运行
3. 测试所有功能

### 测试清单
- [ ] 程序能正常启动
- [ ] 图片导入功能正常
- [ ] 水印预览正常
- [ ] 导出功能正常
- [ ] 模板管理正常
- [ ] 所有设置正常保存

---

## 📊 优化文件大小

### 当前预计大小
- 单文件模式：~50-80 MB
- 目录模式：~40-60 MB

### 减小文件大小的方法

#### 1. 排除不必要的模块
编辑 `build.spec`：
```python
excludes=[
    'pytest',
    'numpy',  # 如果不使用
    'pandas',  # 如果不使用
    ...
]
```

#### 2. 使用 UPX 压缩
```python
upx=True,
upx_exclude=[],
```

#### 3. 使用目录模式（而非单文件）
- 更快的启动速度
- 更小的总体积
- 但需要分发整个目录

---

## 🐛 常见问题

### 1. ModuleNotFoundError
**问题：** 打包后运行报找不到模块

**解决：** 在 hiddenimports 中添加缺失的模块
```python
hiddenimports=['missing_module']
```

### 2. FileNotFoundError (资源文件)
**问题：** 找不到图标或资源文件

**解决：** 检查 datas 配置
```python
datas=[('assets', 'assets')]
```

### 3. 文件过大
**问题：** .exe 文件超过 100MB

**解决：**
- 启用 UPX 压缩
- 排除不必要的库
- 考虑使用目录模式

### 4. 启动缓慢
**问题：** .exe 启动需要很长时间

**解决：**
- 使用目录模式代替单文件模式
- 减少打包的模块数量

---

## 📦 发布清单

### 发布前检查
- [ ] 所有功能测试通过
- [ ] 在干净环境测试通过
- [ ] 文档已更新
- [ ] 版本号已更新
- [ ] 图标正确显示
- [ ] 无控制台窗口
- [ ] 文件大小合理

### 发布文件
```
Release/
├── WatermarkApp.exe       # 可执行文件
├── README.txt             # 使用说明
├── LICENSE.txt            # 许可证
└── CHANGELOG.txt          # 更新日志
```

---

## 🔄 构建命令参考

### 开发测试构建
```bash
# 带控制台，便于调试
pyinstaller --onefile \
    --console \
    --name=WatermarkApp_Debug \
    --icon=assets/icons/app.ico \
    main.py
```

### 生产发布构建
```bash
# 使用 build.py 自动化脚本
python build.py
```

### 手动清理
```bash
# Windows
rmdir /s /q build dist
del /q *.spec

# Linux/WSL
rm -rf build dist *.spec
```

---

## 📝 版本信息

### 添加版本信息文件（可选）

创建 `version_info.txt`：
```
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1, 0, 0, 0),
    prodvers=(1, 0, 0, 0),
    ...
  ),
  kids=[
    StringFileInfo([
      StringTable('040904B0', [
        StringStruct('CompanyName', 'Your Company'),
        StringStruct('FileDescription', '水印处理应用'),
        StringStruct('FileVersion', '1.0.0'),
        StringStruct('ProductName', 'Watermark Localized'),
        ...
      ])
    ]),
    ...
  ]
)
```

---

*最后更新：2025-10-10*  
*适用版本：v1.0*
