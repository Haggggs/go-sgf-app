# 电子书笔记处理自动化脚本

## 概述

这套脚本实现"输入文档 → 自动拆分 → 并行处理 → 自动上传飞书"的完整自动化工作流。

## 脚本清单

| 脚本 | 功能 |
|------|------|
| `process_book.py` | 主入口，一键执行（只执行拆分和启动） |
| `split_book.py` | 按行数拆分电子书 |
| `spawn_subagents.py` | 并行启动多个subagent生成笔记 |
| `merge_notes.py` | 合并所有部分笔记为完整版 |
| `upload_to_feishu.py` | 分次上传到飞书 |

## 使用方法

### 方式一：一键处理（推荐）

```bash
cd ~/.openclaw/workspace/scripts

# 处理一本书（默认每部分3200行）
python3 process_book.py Empire_of_Pain

# 指定每部分行数
python3 process_book.py Filterworld 3200
```

### 方式二：分步执行

```bash
cd ~/.openclaw/workspace/scripts

# 1. 拆分电子书
python3 split_book.py ~/knowledge/电子书/书名.txt 3200

# 2. 启动并行处理（等完成后继续）
python3 spawn_subagents.py 书名 3

# 3. 等待所有任务完成后，合并笔记
python3 merge_notes.py 书名

# 4. 上传飞书
python3 upload_to_feishu.py 书名
```

## 示例：处理 Empire of Pain

```bash
# 1. 拆分（约9000行 -> 3部分）
python3 split_book.py ~/knowledge/电子书/Empire_of_Pain.txt 3200

# 2. 启动3个并行任务
python3 spawn_subagents.py Empire_of_Pain 3

# 3. 等待约15-20分钟...

# 4. 合并
python3 merge_notes.py Empire_of_Pain

# 5. 上传飞书
python3 upload_to_feishu.py Empire_of_Pain
```

## 输出结果

- 笔记文件：`~/knowledge/读书笔记/阅读笔记-{书名}_完整版.md`
- 飞书文档：脚本运行后显示链接

## 注意事项

1. 并行任务需要等待完成（约10-15分钟），无法自动等待
2. 飞书每次append有字数限制，脚本会自动分批上传
3. 确保OpenClaw服务正常运行

## 依赖

- Python 3.7+
- OpenClaw CLI

---

*创建时间: 2026-03-11*
