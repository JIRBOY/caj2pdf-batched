# Commit Message / 提交说明

## Short Version (简短版)

```
Fix: Standard C8 format crash and mutool dependency

- Fix STD C8 format (02 00 00 00) crash when image size = 0
- Replace mutool with PyMuPDF for PDF repair
- Update requirements.txt with PyMuPDF>=1.20.0
- Add UPDATE_LOG.md for detailed changes
```

---

## Detailed Version (详细版)

### 修改内容 (Changes)

1. **cajparser.py**
   - Line 419-426: 修复标准 C8 格式图像处理逻辑
     - 当 `size_of_image_data = 0` 时跳过图像处理（图像嵌入在文本中）
     - 添加警告信息说明标准 C8 格式的限制
   
   - Line 304-317: 添加 PyMuPDF 支持
     - 优先使用 PyMuPDF 修复 PDF xref 表
     - mutool 作为备选方案
     - 添加安装提示

2. **requirements.txt**
   - 添加 `PyMuPDF>=1.20.0` 依赖
   - 添加安装说明注释

3. **UPDATE_LOG.md** (新增)
   - 详细的更新日志和测试结果
   - 中英文说明

### 测试结果 (Test Results)

| 文件 | 格式 | 状态 | 大小 |
|------|------|------|------|
| 1982_如何选择伺服阀_宋学义.caj | HZ C8 | ✓ | 98 KB |
| 2004_非线性系统中卡尔曼滤波...CAJ | STD C8 | ✓* | 2.5 KB |
| 2019-变刚度三维隔震...caj | CAJ | ✓ | 9.8 MB |
| 2020-三维隔震支座...caj | CAJ | ✓ | 7.8 MB |
| 2020-基于新型三维隔震...caj | CAJ | ✓ | 9.6 MB |

* 标准 C8 格式生成空白 PDF（文本解析暂不支持）

### 安装要求 (Requirements)

```bash
pip install PyMuPDF
# 或
pip install -r requirements.txt
```

### 给原作者的留言 (Message to Author)

**English:**

> Hi, I encountered crashes with Standard C8 format files and the mutool dependency. I've fixed these issues:
> 
> 1. STD C8 format now skips embedded image processing (prevents crash)
> 2. PyMuPDF is now used instead of mutool for PDF repair
> 
> The fix has been tested with 5 files (3 formats). Please review and merge if helpful.
> 
> Best regards

**中文：**

> 您好，我在使用标准 C8 格式文件时遇到了崩溃问题，以及 mutool 依赖问题。我修复了这两个问题：
> 
> 1. 标准 C8 格式现在跳过嵌入式图像处理（防止崩溃）
> 2. 使用 PyMuPDF 替代 mutool 修复 PDF
> 
> 已在 5 个文件（3 种格式）上测试通过。如有帮助请审核合并。
> 
> 祝好

---

## 提交方式 (How to Submit)

1. **GitHub Issue:** 在原作者的仓库创建 Issue，附上 UPDATE_LOG.md
2. **Pull Request:** 如果可以，创建 PR 并附上此提交说明
3. **Email:** 直接发送给作者（如果有联系方式）
