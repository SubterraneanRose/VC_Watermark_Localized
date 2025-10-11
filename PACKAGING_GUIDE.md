# Windows 打包指南
# Windows Packaging Guide

## ⚠️ 重要提示

**PyInstaller 必须在 Windows 原生环境中运行，不能在 WSL 中打包！**

- ❌ WSL 打包 → Linux 二进制文件（无法在 Windows 上运行）
- ✅ Windows 打包 → Windows .exe 文件

---

## 🎯 打包步骤

### 步骤 1：在 Windows PowerShell 中打开项目

```powershell
# 打开 PowerShell
# 按 Win+X，选择 "Windows PowerShell" 或 "终端"

# 进入项目目录
cd D:\Vibe_coding\Work2\VC_Watermark_Localized
```

### 步骤 2：检查 Python 环境

```powershell
# 检查 Python 版本（需要 3.8+）
python --version

# 如果显示 "python 不是内部或外部命令"
# 请先安装 Python for Windows: https://www.python.org/downloads/
```

### 步骤 3：安装依赖

```powershell
# 安装所有依赖（包括 PyInstaller）
pip install -r requirements.txt

# 或只安装打包所需的包
pip install Pillow pyinstaller
```

### 步骤 4：运行打包脚本

```powershell
# 方法1：使用自动化脚本（推荐）
python build.py

# 方法2：手动使用 PyInstaller
pyinstaller build.spec --clean --noconfirm

# 方法3：直接打包（不使用配置文件）
pyinstaller --onefile --windowed --icon=assets/icons/app.ico --name=WatermarkApp main.py
```

### 步骤 5：测试可执行文件

```powershell
# 进入输出目录
cd dist

# 运行程序
.\WatermarkApp.exe
```

---

## 🧪 测试清单

运行 `WatermarkApp.exe` 后，测试以下功能：

- [ ] 程序能正常启动，显示主界面
- [ ] 文本水印功能正常
  - [ ] 文本内容显示
  - [ ] 字体、字号、颜色
  - [ ] 粗体、斜体效果
  - [ ] 描边效果
  - [ ] 透明度调节
  - [ ] 九宫格位置
- [ ] 图片水印功能正常
  - [ ] 图片导入
  - [ ] 缩放、旋转、翻转
  - [ ] 透明度调节
- [ ] 图片导入导出
  - [ ] 单张导入
  - [ ] 批量导入
  - [ ] 拖拽导入（如果安装了 tkinterdnd2）
- [ ] 导出设置
  - [ ] 文件命名规则（原名/前缀/后缀）
  - [ ] JPEG 质量调节
  - [ ] 图片尺寸调整
- [ ] 模板管理
  - [ ] 保存模板
  - [ ] 加载模板
  - [ ] 删除模板
- [ ] 预览功能实时更新

---

## 📊 预期结果

### 文件大小
- **单文件模式**：约 50-80 MB
- **目录模式**：约 40-60 MB

### 启动时间
- **单文件模式**：3-5 秒（首次启动）
- **目录模式**：1-2 秒

如果文件过大或启动过慢，参考 [BUILD.md](BUILD.md) 进行优化。

---

## ❌ 常见错误

### 1. "python 不是内部或外部命令"

**原因：** Windows 上未安装 Python

**解决：**
1. 从 https://www.python.org/downloads/ 下载 Python
2. 安装时勾选 "Add Python to PATH"
3. 重启 PowerShell

### 2. "pip 不是内部或外部命令"

**原因：** pip 未安装或未加入 PATH

**解决：**
```powershell
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

### 3. "ModuleNotFoundError: No module named 'PIL'"

**原因：** 依赖未安装

**解决：**
```powershell
pip install Pillow
```

### 4. "FileNotFoundError: assets/icons/app.ico"

**原因：** 图标文件不存在

**解决：**
```powershell
# 运行图标生成脚本
python create_icon.py
```

### 5. 打包后无法运行

**可能原因：**
- 在 WSL 中打包了（生成的是 Linux 文件）
- 缺少 hidden imports
- 资源文件未正确打包

**解决：**
- 确保在 Windows PowerShell 中打包
- 检查 build.spec 中的 hiddenimports 和 datas 配置
- 查看 BUILD.md 了解详细配置

---

## 📝 Git 提交（在 WSL 中执行）

打包测试通过后，提交最终版本：

```bash
# 在 WSL 终端中
cd /mnt/d/Vibe_coding/Work2/VC_Watermark_Localized

git add .
git commit -m "build: v1.0 正式版完成

✅ 所有功能测试通过
✅ Windows .exe 打包成功
✅ 用户手册完善

发布: v1.0 正式版"

git tag -a v1.0 -m "v1.0: 正式版发布

核心功能:
- 文本/图片水印
- 批量处理
- 模板管理
- 高级样式控制
- Windows 独立可执行文件"

git push origin development
git push origin v1.0
```

---

## 🎉 发布清单

- [ ] 打包成功生成 .exe
- [ ] 所有功能测试通过
- [ ] 在干净的 Windows 环境测试
- [ ] 文档完善（README、USAGE、BUILD）
- [ ] Git 提交并打 tag
- [ ] 推送到远程仓库

---

*最后更新：2025-10-10*  
*目标版本：v1.0*

