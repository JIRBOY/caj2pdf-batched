# CAJ/KDH/NH 批量转换程序 - 使用说明

## 快速开始

### 运行程序

```bash
python caj2pdf_batch_gui.py
```

或者在 Windows 上直接双击运行（如果关联了 Python）：

```
caj2pdf_batch_gui.py
```

## 功能特性

- **支持的格式**: CAJ、KDH、NH（知网学位论文格式）
- **批量转换**: 自动搜索指定目录下的所有支持文件
- **递归搜索**: 可选择是否搜索所有子目录
- **原始文件管理**: 可选择转换后是否删除原始文件
- **进度显示**: 实时显示转换进度和日志

## 界面说明

### 1. 源目录
- 点击"浏览"按钮选择包含 CAJ/KDH/NH 文件的目录
- 或直接在输入框中粘贴目录路径

### 2. 选项
- **递归搜索子目录**: 勾选后会搜索所有子文件夹
- **转换后删除原始文件**: 勾选后会在转换成功后删除原文件

### 3. 文件列表
- 点击"扫描文件"后显示找到的所有支持的文件
- 显示找到的文件总数

### 4. 进度
- 显示当前转换进度（百分比和文件计数）

### 5. 日志
- 显示详细的转换过程日志
- 绿色表示成功，红色表示错误

## 使用步骤

1. 选择源目录
2. 勾选需要的选项（递归搜索、删除原文件）
3. 点击"扫描文件"
4. 确认文件列表正确
5. 点击"开始转换"
6. 等待转换完成

## 依赖要求

### 必需
- Python 3.3+
- PyPDF2
- imagesize
- Pillow

### 外部工具
- **mutool**: 用于 PDF 修复和优化
  - Windows: 可从 [MuPDF 官网](https://mupdf.com/downloads/) 下载
  - Linux: `sudo apt install mupdf-tools` 或 `sudo dnf install mupdf`
  - macOS: `brew install mupdf`

### 安装依赖

```bash
pip install -r requirements.txt
```

## 命令行用法

如果你更喜欢命令行，也可以使用原始的单文件转换命令：

```bash
# 显示文件信息
python cajparser.py show input.caj

# 转换单个文件
python cajparser.py convert input.caj -o output.pdf

# 添加目录到已转换的 PDF
python cajparser.py outlines input.caj -o output.pdf
```

## 注意事项

1. **NH 格式支持**: NH 格式文件会被尝试使用 HN 格式的解码器处理，如果遇到不支持的文件，会显示错误信息

2. **转换时间**: 大文件或多文件批量转换可能需要较长时间，请耐心等待

3. **文件占用**: 转换过程中请勿删除或移动源文件

4. **输出位置**: PDF 文件会保存在与原始文件相同的目录下

## 故障排除

### "Unknown file type" 错误
- 该文件格式不支持或文件已损坏
- 某些 CAJ 文件使用 HN 格式，目前支持有限

### "mutool 命令未找到" 错误
- 请安装 MuPDF 工具包
- 确保 mutool 在系统 PATH 中

### GUI 无法启动
- 确保 tkinter 已安装：`python -m tkinter` 应该能打开示例窗口
- Linux 用户可能需要安装：`sudo apt install python3-tk`

## 技术细节

本程序基于 [caj2pdf](https://github.com/JeziL/caj2pdf) 项目开发，核心转换逻辑来自原作者的贡献。

### 文件格式说明

- **CAJ 格式**: 知网主要的专有格式
- **HN 格式**: CAJ 文件内部的一种变体格式
- **C8 格式**: CAJ 文件的另一种变体
- **KDH 格式**: 知网另一种文档格式，使用简单的异或加密

### 转换原理

1. **CAJ/C8 格式**: 提取内嵌的 PDF 数据，修复 PDF 结构，添加目录大纲
2. **HN 格式**: 解析页面数据，解码图像（JBIG/JPEG），重新生成 PDF
3. **KDH 格式**: 解密数据，提取 PDF 内容

## 许可证

本项目基于 [GLWTPL](https://github.com/me-shaon/GLWTPL) (Good Luck With That Public License) 许可证开源。

## 贡献

如遇到转换问题或有改进建议，欢迎提交 Issue 或 Pull Request。
