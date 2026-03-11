# 飞书大文档分次上传技能

## 概述

飞书文档的 `append` 操作有字数限制（每次约1-2万字/70-80个block）。当需要上传超长文档时，需要分多次发送。

## 上传流程

### 步骤1：创建空文档

```python
feishu_doc(
  action="create",
  title="文档标题"
)
```

返回 `doc_token`（如 `VwBidDo2goGQv4xqkhRcQRW9nAg`）

### 步骤2：读取文件内容

```python
read(
  file_path="文件路径.md",
  limit=每次读取行数,
  offset=起始行号
)
```

建议每次读取 300-500 行内容

### 步骤3：分次追加内容

```python
feishu_doc(
  action="append",
  content="要追加的内容（Markdown格式）",
  doc_token="文档token"
)
```

每次发送约 1-2万字，发送后检查 block 数量

### 步骤4：重复步骤2-3

直到文件全部发送完毕

## 代码示例

```python
# 1. 创建文档
result = feishu_doc(action="create", title="超长文档")
doc_token = result["doc_token"]

# 2. 分批读取并发送
offset = 1
while True:
    # 读取下一批内容
    content = read(file_path="长文档.md", limit=400, offset=offset)
    if not content:
        break
    
    # 发送到飞书
    feishu_doc(
        action="append",
        content=content,
        doc_token=doc_token
    )
    
    offset += 400
    print(f"已发送 {offset} 行")
```

## 注意事项

1. **分批大小**：每次 300-500 行比较合适（约1-2万字）
2. **检查进度**：用 `wc -c 文件名` 检查文件总大小
3. **避免超时**：大文件可以分多个子任务并行处理
4. **备用方案**：也可以用 `upload_file` 上传到云盘（但不会直接显示在文档里）

## 相关工具

- feishu_doc: 文档操作（create, append, read等）
- feishu_drive: 云盘操作（upload_file, delete等）
- read: 读取本地文件
