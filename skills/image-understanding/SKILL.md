# Image Understanding Skill

## 描述
通过 MCP 协议调用 MiniMax 进行图片理解分析

## 触发关键词
- image
- 图片分析
- 图像理解
- picture
- 照片

## 文件结构
```
image-understanding/
├── SKILL.md          # 本文件
├── README.md          # 说明文档
└── image_handler.py   # 核心处理程序
```

## 使用方式

### Python 调用
```python
import sys
sys.path.append('/Users/galthran2027/.openclaw/workspace/skills/image-understanding')
from image_handler import ImageUnderstanding

# 初始化 MCP 连接
handler = ImageUnderstanding("http://localhost:3000/mcp")
handler.initialize()

# 分析图片
result = handler.analyze_image("/path/to/image.jpg", "描述这张图片")
print(result)
```

### 命令行调用
```bash
python3 ~/.openclaw/workspace/skills/image-understanding/image_handler.py --image /path/to/image.jpg --prompt "描述这张图片"
```

## MCP 要求

### MCP 服务器
- 地址：`http://localhost:3000/mcp`
- 需要实现工具：`understand_image`

### 工具参数
```json
{
  "name": "understand_image",
  "arguments": {
    "prompt": "描述这张图片",
    "image_source": "data:image/jpeg;base64,..."
  }
}
```

## 依赖
- requests
- base64

## 示例输出
```json
{
  "result": "这张图片显示了一个..."
}
```