# GitHub Pull Request 提交指南

## 步骤 1: Fork 原仓库

1. 访问 https://github.com/JeziL/caj2pdf
2. 点击右上角的 **Fork** 按钮
3. 等待 Fork 完成，你会被重定向到你的 fork 仓库（`你的用户名/caj2pdf`）

## 步骤 2: 克隆你的 Fork 到本地

打开 Git Bash 或命令行，执行：

```bash
# 进入你的代码目录
cd Y:\

# 克隆你的 fork（替换 YOUR_USERNAME 为你的 GitHub 用户名）
git clone https://github.com/YOUR_USERNAME/caj2pdf.git

# 进入目录
cd caj2pdf
```

## 步骤 3: 添加更新的文件

将修改的文件复制到你克隆的目录中：

```bash
# 复制修改的文件（在 caj2pdf 目录中执行）
copy Y:\caj2pdf-batched\cajparser.py .
copy Y:\caj2pdf-batched\requirements.txt .
copy Y:\caj2pdf-batched\UPDATE_LOG.md .
```

## 步骤 4: 配置 git（第一次使用需要）

```bash
# 设置你的用户名和邮箱
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

## 步骤 5: 提交更改

```bash
# 查看更改的文件
git status

# 添加文件到暂存区
git add cajparser.py requirements.txt UPDATE_LOG.md

# 提交
git commit -m "Fix: Standard C8 format crash & mutool dependency

- Fix STD C8 format (02 00 00 00) crash when image size = 0
- Replace mutool with PyMuPDF for PDF repair
- Update requirements.txt with PyMuPDF>=1.20.0
- Add UPDATE_LOG.md for detailed changes"

# 推送到 GitHub
git push origin master
```

## 步骤 6: 创建 Pull Request

1. 访问你的 fork 仓库：`https://github.com/YOUR_USERNAME/caj2pdf`
2. 你会看到提示 "This branch is X commits ahead of JeziL:master"
3. 点击 **Contribute** → **Open pull request**
4. 填写 PR 信息：
   - **Title**: `Fix: Standard C8 format crash & mutool dependency (with PyMuPDF)`
   - **Description**: 复制下面的内容

## PR 描述模板

```markdown
## What problem does this fix?

1. **Standard C8 format crash**: Files with version marker `02 00 00 00` crash during conversion
2. **mutool dependency**: Conversion fails if `mutool` is not installed

## Solution

1. Fixed STD C8 image handling - skip processing when size=0 (embedded in text)
2. Added PyMuPDF support as primary method, mutool as fallback

## Test Results

| Format | Status | Notes |
|--------|--------|-------|
| HZ C8 | ✓ | Works |
| STD C8 | ✓* | Converts (blank PDF) |
| CAJ | ✓ | Works with PyMuPDF |

*Text parsing not supported yet

## Installation

```bash
pip install PyMuPDF
```

## Files Changed

- `cajparser.py` - Fix image handling + PyMuPDF support
- `requirements.txt` - Add PyMuPDF dependency
- `UPDATE_LOG.md` - Detailed changelog
```

5. 点击 **Create pull request**

## 步骤 7: 等待审核

- 原作者会收到通知
- 可能需要回复一些问题
- 如需修改，本地修改后再次 `git push` 即可

---

## 快速命令汇总

```bash
# 克隆
git clone https://github.com/YOUR_USERNAME/caj2pdf.git
cd caj2pdf

# 复制文件
copy Y:\caj2pdf-batched\cajparser.py .
copy Y:\caj2pdf-batched\requirements.txt .
copy Y:\caj2pdf-batched\UPDATE_LOG.md .

# 提交
git add cajparser.py requirements.txt UPDATE_LOG.md
git commit -m "Fix: Standard C8 format crash & mutool dependency"
git push origin master
```

---

## 需要帮助？

如果在任何步骤遇到问题，请告诉我具体错误信息。
