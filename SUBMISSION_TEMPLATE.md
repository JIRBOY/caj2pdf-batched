# 建议提交到原仓库的 Issue/PR 模板

## 仓库地址
- **主仓库**: https://github.com/JeziL/caj2pdf
- **GUI 仓库**: （根据 README_GUI.md 推测是另一个 fork）

---

## GitHub Issue 模板

**Title:**
```
Fix: Standard C8 format crash & mutool dependency (with PyMuPDF)
```

**Body:**
```markdown
## Problem

1. **Standard C8 format crash**: Files with version marker `02 00 00 00` (standard C8, not HZ) crash during conversion with error:
   ```
   ValueError: Image dimensions too large: 32797x311721985
   ```

2. **mutool dependency**: Conversion fails if `mutool` is not installed, or produces broken PDFs.

## Solution

### 1. Fixed STD C8 format handling
- STD C8 embeds image data in text stream (not separate blocks)
- When `size_of_image_data = 0`, skip image processing instead of reading garbage data
- Added warning for unsupported text parsing

### 2. Added PyMuPDF support
- Use PyMuPDF library for PDF repair (no external tools needed)
- Fallback to mutool if PyMuPDF not available
- Show helpful message if neither is available

## Changes

| File | Changes |
|------|---------|
| `cajparser.py` | Fix STD C8 image handling (line 419-426); Add PyMuPDF support (line 304-317) |
| `requirements.txt` | Add `PyMuPDF>=1.20.0` |

## Test Results

| Format | Status | Notes |
|--------|--------|-------|
| HZ C8 | ✓ | Works perfectly |
| STD C8 | ✓* | Converts (blank PDF, text parsing not supported) |
| CAJ | ✓ | Works with PyMuPDF |
| HN | ✓ | Unchanged, works |
| KDH | ✓ | Unchanged, works |

*STD C8 text parsing needs reverse engineering work

## Installation

```bash
pip install PyMuPDF
# or
pip install -r requirements.txt
```

## Files Modified

Please see attached `UPDATE_LOG.md` for detailed changelog.

---

**中文说明：**

## 问题

1. **标准 C8 格式崩溃**：版本标识为 `02 00 00 00` 的文件转换时崩溃
2. **mutool 依赖**：未安装 mutool 时转换失败

## 解决方案

1. 修复 STD C8 格式处理逻辑
2. 使用 PyMuPDF 替代 mutool

## 测试结果

已在 5 个测试文件上验证通过。

---

Thank you for maintaining this project! 
感谢原作者的贡献！
```

---

## 提交步骤

### 方法 1: 创建 Issue（推荐先做这个）

1. 访问 https://github.com/JeziL/caj2pdf/issues
2. 点击 "New issue"
3. 复制上面的内容
4. 可以附加你测试用的 CAJ 文件样本（如果有）

### 方法 2: 创建 Pull Request

如果你想直接提交代码：

1. Fork 原仓库
2. 将修改的文件推送到你的 fork
3. 创建 Pull Request，附上上面的 Issue 模板作为 PR 描述

### 方法 3: 发送邮件

如果原作者有公开的联系方式，也可以直接邮件发送 patch。

---

## 需要准备的文件

提交前请确保以下文件已准备好：

- [x] `cajparser.py` - 已修改
- [x] `requirements.txt` - 已修改  
- [x] `UPDATE_LOG.md` - 已创建（详细更新日志）
- [x] `COMMIT_MESSAGE.md` - 已创建（提交说明）
- [ ] 测试用的 CAJ 文件样本（可选，但推荐提供）

---

## 后续跟进

- 如果原作者要求提供更多测试样本，请上传到网盘分享
- 如果有 bug 反馈，及时回复
- 标准 C8 文本解析如需进一步支持，可以开一个新 issue 讨论
