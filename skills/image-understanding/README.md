# Image Understanding Skill

## 功能
通过 MCP 协议调用 MiniMax 进行图片理解分析

## 使用方式
```python
from image_handler import ImageUnderstanding

# 初始化
handler = ImageUnderstanding("http://localhost:3000/mcp")
handler.initialize()

# 分析图片
result = handler.analyze_image("/path/to/image.jpg", "描述这张图片")
print(result)
```

## MCP 配置要求
- MCP 服务器地址：`http://localhost:3000/mcp`
- 需要实现 `understand_image` 工具

## 依赖
- requests
- base64