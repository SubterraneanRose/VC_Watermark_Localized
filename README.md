# 水印处理本地应用 (Watermark Localized)

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)

一个基于 Python 开发的本地水印处理应用，支持批量添加文本和图片水印，最终可打包为独立的 Windows 可执行文件。

## 📋 项目概述

### 项目目标
- 提供简单易用的图片水印处理工具
- 支持批量处理提高工作效率
- 提供丰富的自定义选项满足不同需求
- 实现跨格式兼容和高质量输出

### 核心特性
- 🖼️ **多格式支持**：JPEG、PNG、BMP、TIFF
- 📝 **文本水印**：自定义文本、字体、颜色、透明度
- 🖼️ **图片水印**：支持透明通道的 PNG 水印
- 🎯 **灵活定位**：九宫格预设位置 + 自由拖拽
- 🔄 **批量处理**：支持文件夹批量导入导出
- 💾 **模板管理**：保存和加载水印配置模板
- ⚡ **实时预览**：所见即所得的编辑体验

## 🚀 快速开始

### 系统要求
- Windows 10/11
- Python 3.8+ (开发环境)

### 安装依赖
```bash
# 克隆项目
git clone <repository-url>
cd VC_Watermark_Localized

# 安装依赖
pip install -r requirements.txt
```

### 运行应用
```bash
python main.py
```

## 📁 项目结构

```
VC_Watermark_Localized/
├── README.md                 # 项目说明文档
├── coef.md                   # 产品需求文档 (PRD)
├── raw_requirements.txt      # 原始需求文档
├── LICENSE                   # 开源协议
├── requirements.txt          # Python 依赖包
├── main.py                   # 主程序入口
├── src/                      # 源代码目录
│   ├── gui/                  # 图形界面模块
│   ├── core/                 # 核心处理模块
│   ├── utils/                # 工具函数
│   └── config/               # 配置文件
├── assets/                   # 资源文件
│   ├── icons/                # 图标文件
│   ├── templates/            # 默认模板
│   └── examples/             # 示例图片
├── tests/                    # 测试文件
└── docs/                     # 文档目录
```

## 🎯 功能特性

### 文件处理
- **导入方式**：拖拽、文件选择器、批量导入、文件夹导入
- **格式支持**：JPEG、PNG、BMP、TIFF（输入/输出）
- **导出选项**：自定义命名规则、质量调节、尺寸调整

### 水印功能
#### 文本水印
- 自定义文本内容
- 字体选择（系统字体、字号、样式）
- 颜色选择（调色板）
- 透明度调节（0-100%）
- 样式效果（阴影、描边）

#### 图片水印
- 支持 PNG 透明通道
- 按比例或自由缩放
- 透明度调节
- 旋转和翻转

### 布局控制
- **预设位置**：九宫格布局（四角、中心）
- **自由定位**：鼠标拖拽调整位置
- **实时预览**：所有调整即时显示效果

### 配置管理
- **模板保存**：保存当前水印设置
- **模板管理**：加载、编辑、删除模板
- **自动加载**：启动时恢复上次设置

## 🛠️ 开发计划

### 当前状态
- ✅ 项目需求分析和 PRD 文档
- ✅ 基础项目结构搭建
- 🔄 正在开发中...

### 开发里程碑

#### 第一阶段：基础框架 (P0)
- [ ] 主界面设计和布局
- [ ] 基础图片导入导出功能
- [ ] 文件格式支持验证

#### 第二阶段：核心功能 (P0)
- [ ] 文本水印基础功能
- [ ] 九宫格位置选择
- [ ] 实时预览系统

#### 第三阶段：增强功能 (P1)
- [ ] 批量处理功能
- [ ] 透明度调节
- [ ] 文件命名规则
- [ ] 模板管理系统

#### 第四阶段：高级功能 (P2)
- [ ] 字体样式选择
- [ ] 图片水印功能
- [ ] 旋转翻转功能
- [ ] 图片质量调节

#### 第五阶段：优化打包
- [ ] 性能优化
- [ ] 错误处理完善
- [ ] 打包为独立可执行文件

## 🧪 测试

### 运行测试
```bash
# 运行所有测试
python -m pytest tests/

# 运行特定测试
python -m pytest tests/test_core.py
```

### 测试覆盖
- 各种图片格式导入导出
- 水印效果准确性验证
- 批量处理稳定性
- 界面交互响应

## 📦 打包发布

### 构建可执行文件
```bash
# 使用 PyInstaller 打包
pyinstaller --onefile --windowed main.py

# 生成的文件在 dist/ 目录
```

### 发布版本
- **v1.0**：基础功能完整版本
- **v1.1**：添加高级功能A类（质量调节、尺寸调整）
- **v1.2**：添加高级功能B类（字体样式选择）
- **v1.3**：添加高级功能C类和D类（图片水印、旋转翻转）
- **v1.4**：性能优化和用户体验提升

## 🤝 贡献指南

### 开发环境设置
1. Fork 项目到您的 GitHub 账户
2. 克隆项目到本地
3. 创建功能分支：`git checkout -b feature/your-feature-name`
4. 提交更改：`git commit -m "Add your feature"`
5. 推送分支：`git push origin feature/your-feature-name`
6. 创建 Pull Request

### 代码规范
- 遵循 PEP 8 Python 代码规范
- 使用有意义的变量和函数命名
- 添加适当的注释和文档字符串
- 编写单元测试覆盖新功能

## ⚠️ 已知限制

详见 [KNOWN_ISSUES.md](KNOWN_ISSUES.md)

**主要限制：**
- 旋转和翻转功能仅适用于图片水印
- 斜体和描边效果互斥

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 📞 联系方式

- 项目问题：[GitHub Issues](https://github.com/SubterraneanRose/VC_Watermark_Localized/issues)
- 功能建议：[GitHub Discussions](https://github.com/SubterraneanRose/VC_Watermark_Localized/discussions)

## 🙏 致谢

感谢所有为这个项目做出贡献的开发者和用户！

---

**注意**：本项目目前处于开发阶段，部分功能可能尚未完全实现。请查看 [PRD 文档](coef.md) 了解详细的功能规划。

*最后更新：2025年*

