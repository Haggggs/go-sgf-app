# OCR + MiniMax 整合版 Skill

## 功能
整合 EasyOCR + MiniMax 图像理解，提供更强大的文字识别能力

## 优势对比

| 方式 | 适用场景 | 优点 | 缺点 |
|------|----------|------|------|
| EasyOCR | 清晰印刷体 | 快速、精确 | 复杂排版差 |
| MiniMax | 复杂图像 | 语义理解强 | 较慢 |
| **整合版** | **所有场景** | **双重验证** | - |

## 使用方式

### 命令行
```bash
# 双重验证（推荐）
python3 ocr_handler.py -i image.jpg -m dual

# 仅 EasyOCR
python3 ocr_handler.py -i image.jpg -m easyocr

# 仅 MiniMax
python3 ocr_handler.py -i image.jpg -m minimax

# 处理 PDF
python3 ocr_handler.py -i document.pdf -o output_dir
```

### Python 调用
```python
from ocr_handler import IntegratedOCR

ocr = IntegratedOCR()

# 双重处理
result = ocr.process_dual("image.jpg")
print(result["minimax"])  # MiniMax 识别结果
print(result["easyocr"])   # EasyOCR 识别结果

ocr.close()
```

## 处理模式

| 模式 | 说明 |
|------|------|
| `easyocr` | 仅使用 EasyOCR |
| `minimax` | 仅使用 MiniMax |
| `dual` | 双重验证（推荐）|

## 依赖

- EasyOCR + pdf2image（已有）
- MiniMax MCP（已有）

## 位置
`~/.openclaw/workspace/skills/ocr-minimax/`
