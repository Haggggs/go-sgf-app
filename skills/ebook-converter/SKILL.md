# 电子书转换 Skill

## 功能
将 EPUB、PDF 格式的电子书转换为 TXT 文本，并自动复制到知识库

## 使用前提

### 1. 安装 Calibre (Mac)
```bash
# 方法1: Homebrew
brew install calibre

# 方法2: 官网下载
# https://calibre-ebook.com/download
```

### 2. 安装 pdftotext (Mac)
```bash
# 通常预装，如未安装:
brew install poppler
```

## 使用方式

### 命令行转换
```bash
# 转换单个文件
python3 ~/.openclaw/workspace/skills/ebook-converter/converter.py -i "/path/to/book.epub"

# 转换并自动复制到知识库
python3 ~/.openclaw/workspace/skills/ebook-converter/converter.py -i "/path/to/book.epub" --copy

# 转换整个文件夹
python3 ~/.openclaw/workspace/skills/ebook-converter/converter.py -i "/path/to/folder/" --copy

# 指定输出目录
python3 ~/.openclaw/workspace/skills/ebook-converter/converter.py -i "book.epub" -o "/custom/output/"
```

### 参数说明

| 参数 | 说明 |
|------|------|
| `-i, --input` | 输入文件/文件夹路径 |
| `-o, --output` | 输出目录 (默认: /tmp/) |
| `--copy` | 转换后自动复制到知识库 |
| `--knowledge-dir` | 知识库路径 (默认: ~/.openclaw/workspace/knowledge/电子书/) |
| `--format` | 输出格式 (默认: txt) |

## 支持格式

| 输入格式 | 输出格式 |
|----------|----------|
| EPUB | TXT |
| PDF | TXT |
| MOBI | TXT |
| AZW3 | TXT |
| HTML | TXT |

## 工作流程

1. **检测输入文件类型**
2. **选择转换方式**
   - EPUB/MOBI/AZW3/HTML → 使用 Calibre ebook-convert
   - PDF → 使用 pdftotext
3. **清理文本** (可选)
4. **复制到知识库** (如指定 --copy)

## 知识库位置

- 默认路径: `~/.openclaw/workspace/knowledge/电子书/`
- 可自定义: `--knowledge-dir`

## 常见问题

### Calibre 未找到
```bash
# 添加到 PATH
export PATH="/Applications/calibre.app/Contents/MacOS:$PATH"

# 或使用完整路径
"/Applications/calibre.app/Contents/MacOS/ebook-convert"
```

### PDF 转换乱码
- 尝试使用 OCR 模式: 添加 `--ocr` 参数
- 或使用 ocr-minimax skill

## 依赖

- Calibre (ebook-convert)
- poppler (pdftotext)
- Python 3.8+

## 位置
`~/.openclaw/workspace/skills/ebook-converter/`
