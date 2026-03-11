# 飞书云盘文档删除技能

## 功能
删除飞书云盘中的文档（docx、sheet、bitable等文件）

## 删除文档

### 方法：使用 feishu_drive 的 delete action

```python
feishu_drive(
  action="delete",
  file_token="文档的file_token",  # 从URL中提取，如 https://feishu.cn/docx/XXXXXX 中的 XXXXXX
  type="docx"  # 文件类型：docx, sheet, bitable, doc, folder 等
)
```

### 参数说明
| 参数 | 必填 | 说明 |
|------|------|------|
| file_token | ✅ | 文档的file_token，从URL中提取 |
| type | ✅ | 文件类型：docx, sheet, bitable, doc, folder |

### 示例

**删除文档：**
```python
feishu_drive(
  action="delete",
  file_token="Y288dTnNIo6MO9xUPUCcZ7xIn1d",
  type="docx"
)
```

**删除多维表格：**
```python
feishu_drive(
  action="delete",
  file_token="A3oYbTrkeaL1VAsr3Drc76DKnnc",
  type="bitable"
)
```

## 获取 file_token 的方法

### 从文档URL提取
- 文档URL：`https://xxx.feishu.cn/docx/XXXXXXXX`
- file_token：`XXXXXXXX`

### 通过 feishu_drive info 获取
```python
feishu_drive(
  action="info",
  file_token="XXXXXXXX"
)
```

## 常见问题

### 1. 删除失败返回400错误
- 检查是否添加了 `type` 参数
- 文档类型必须是 `docx`，不是 `doc`

### 2. 无权限错误
- 需要将文档分享给机器人并赋予编辑权限
- 或将文档放在机器人有权限的文件夹中

### 3. 文档进入回收站
- 删除的文档会进入飞书回收站，30天后自动清理
- 不是永久删除

## 相关工具
- feishu_drive: 云盘文件操作（list, info, delete, move, create_folder）
- feishu_doc: 文档操作（create, read, write, append等）
