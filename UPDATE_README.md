# 2026-04-03 更新说明

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 转换 CAJ 文件
python caj2pdf.py convert 你的文件.caj 输出.pdf
```

## 本次更新

### 修复内容

1. **标准 C8 格式崩溃修复**
   - 修复版本标识 `02 00 00 00` 的 C8 文件转换崩溃问题
   - 注意：此格式文本解析暂不支持，生成空白 PDF

2. **PyMuPDF 支持**
   - 新增 PyMuPDF 支持，替代 mutool 命令行工具
   - 更稳定，跨平台兼容性更好

### 安装

```bash
pip install PyMuPDF
```

或安装全部依赖：

```bash
pip install -r requirements.txt
```

### 文件清单

| 文件 | 说明 |
|------|------|
| `cajparser.py` | 核心转换逻辑（已更新） |
| `requirements.txt` | Python 依赖列表（已更新） |
| `UPDATE_LOG.md` | 详细更新日志 |
| `COMMIT_MESSAGE.md` | 提交说明 |
| `SUBMISSION_TEMPLATE.md` | GitHub Issue/PR 模板 |

## 支持的格式

| 格式 | 状态 | 说明 |
|------|------|------|
| CAJ | ✓ | 完全支持 |
| HN | ✓ | 完全支持 |
| C8-HZ | ✓ | 新版 C8，完全支持 |
| C8-STD | ✓* | 标准 C8，图像跳过，文本不支持 |
| KDH | ✓ | 完全支持 |
| TEB | ? | 未测试 |

* 标准 C8 格式的文本解析需要进一步逆向工程

## 问题反馈

如遇到转换问题，请在 GitHub 提交 Issue：
https://github.com/JeziL/caj2pdf/issues

## 贡献

本次更新由社区贡献者完成，代码将提交给原仓库。

---

**更新前需要 mutool：** ❌
**更新后只需要 PyMuPDF：** ✓
