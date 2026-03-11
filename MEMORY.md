# 重要信息记录

## 用户信息
- **名字**: Devi (用户给我起的名字)
- **邮箱**: gc666666@sina.com

## 配合方式
- 记住用户偏好：详细、对比、实战
- 行动派：持续工作直到用户说停
- 结论先行，直接了当
- 详细分析 + 对比表格 + 数据支撑

## 重要：读书笔记要求
- **字数：4-5万字**，可以超过5万，但不能低于4万
- 格式：书籍概述、历史背景、人物分析、主题探讨、精彩片段、读后感
- **每次用 Calibre 转换电子书后，必须保存 TXT 到知识库**
- 保存路径：`~/.openclaw/workspace/knowledge/电子书/`
- 命名格式：`书名_作者.txt`
- 同步到 Obsidian：每晚10点 Cron job 会自动同步

## 联网搜索规范（重要！）

**默认使用：MiniMax MCP Web Search**
- 脚本：`~/.openclaw/workspace/skills/web-search/search_handler.py`
- 命令：`python3 search_handler.py "搜索内容"`
- MCP会自动启动和关闭，**不需要Brave API key**

**图像理解：MiniMax MCP 图像理解**
- 使用 image 工具时自动调用 MiniMax 模型
- 无需额外配置

## Cron Job 规范

### 脚本存放位置（必须遵循）

| 类型 | 路径 | 说明 |
|------|------|------|
| **Cron脚本** | `~/.openclaw/workspace/scripts/` | 所有定时任务脚本 |
| **Agent脚本** | `~/.openclaw/workspace/.agents/` | 代理相关脚本 |

### crontab 正确配置

```
# 每日任务
0 5 * * * /Users/galthran2027/.openclaw/workspace/scripts/daily_tasks.sh
0 22 * * * /Users/galthran2027/.openclaw/workspace/scripts/devi_daily.sh

# 围棋任务
0 1 * * * /Users/galthran2027/.openclaw/workspace/scripts/go_players_step1.sh
0 2 * * * /Users/galthran2027/.openclaw/workspace/scripts/go_players_step2.sh
0 3 * * * /Users/galthran2027/.openclaw/workspace/scripts/go_players_step3.sh
0 4 * * * /Users/galthran2027/.openclaw/workspace/scripts/go_players_step4.sh

# 建议任务
15 11 * * * /Users/galthran2027/.openclaw/workspace/scripts/daily_suggestions.sh

# 阿狗健康
0 8,9,12,16,20 * * * /Users/galthran2027/.openclaw/workspace/agents/a_gou_cron.sh
```

### 注意事项
1. **禁止使用 `~` 或相对路径** - 必须用绝对路径
2. **不要复制脚本到 workspace/ 根目录** - 始终在 scripts/ 目录更新
3. **日志路径** - 统一写到 ~/.openclaw/workspace/logs/

## 邮箱配置（重要！不要忘记）
- **发件人**: qrqrrqqe@gmail.com
- **Gmail密码**: GCclaw008$ （用于YouTube/Google登录）
- **收件人**: gc666666@sina.com （这是用户的邮箱！）
- **SMTP密码**: erqg wcvl ljzd koxm
- **SMTP服务器**: smtp.gmail.com:587
- **发送邮件方法**: 使用Python smtplib + email模块

### 发送邮件示例代码
```python
import smtplib, ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

smtp_server = 'smtp.gmail.com'
port = 587
sender = 'qrqrrqqe@gmail.com'
password = 'btyk xful jmmd olzk'
receiver = 'gc666666@sina.com'

msg = MIMEMultipart()
msg['Subject'] = '标题'
msg['From'] = sender
msg['To'] = receiver
msg.attach(MIMEText('内容', 'plain'))

# 添加附件
with open('图片路径', 'rb') as f:
    img = MIMEImage(f.read())
    img.add_header('Content-Disposition', 'attachment', filename='文件名.png')
    msg.attach(img)

context = ssl.create_default_context()
with smtplib.SMTP(smtp_server, port) as server:
    server.starttls(context=context)
    server.login(sender, password)
    server.send_message(msg)
```

---

## 知识库体系

### 主要知识库 (Obsidian)
**路径**: ~/Obsidian/DeviKnowledge/

| 目录 | 内容 |
|------|------|
| devi/plans | 21个临床内容计划 |
| devi/roles.md | 角色定义 |
| devi/四种疾病最新医学研究进展报告2024-2026.md | **每天更新的四种疾病医学研究进展** |
| agou/ | 健康、医学文献 |
| amao/ | 儿子学习计划 |
| projects/ | dashboard、围棋、竞品分析 |

### ⚠️ 重要：每日四种疾病更新
- **每次生成四种疾病医学研究进展报告后，必须保存到知识库**
- 保存路径：`~/Obsidian/DeviKnowledge/devi/四种疾病最新医学研究进展报告2024-2026.md`
- 可以覆盖旧文件或创建带日期的新文件

### 本地备份
**路径**: ~/.openclaw/workspace/knowledge/
- 与Obsidian同步的备份副本

---

## 同步机制

### 每日任务 (5点cron)
1. 执行 daily_tasks.sh
2. 发送邮件报告
3. **自动保存到 ~/Obsidian/DeviKnowledge/**
4. 同时备份到本地 knowledge/

### 记住要点
- **主要入口**: Obsidian
- **工作区**: ~/.openclaw/workspace/
- **知识库文档**: knowledge/OBSIDIAN_SYNC.md

---

## 2026-03-08 本周总结

### 主要成果
1. **ASEI综合情绪指数体系 v1.0** - 正式发布
   - 四大模块：价格行为、资金行为、风险偏好、流动性
   - 定时任务：工作日8:45晨报、17:30午报
   - 文档和计算器已完成

2. **OCR + MiniMax 整合版 Skill** - 创建完成
   - 支持dual/easyocr/minimax三种模式
   - 成功识别繁体中文PDF

3. **Web Search + MCP 设为默认**

### 本周项目
- 03-02: OCR电子书处理优化
- 03-03: DCT中国监管研究
- 03-05: 能力进化系统
- 03-06/07: 情绪指数研究 (VIX)
- 03-08: ASEI体系 + OCR整合

---

## 2026-03-03 重要记录

### DCT 中国监管研究
- 完成去中心化临床试验(DCT)中国监管环境深度研究
- 验证来源：CDE、医肿GCP中心、泰格医药
- 报告位置：~/Downloads/DCT-完整版-修订.md

### 技术经验
- **Cron重复发送**：系统bug，cron运行1次但消息发送2次
- **YouTube字幕**：yt-dlp下载，部分需登录
- **Feishu图片**：平台有时不渲染图片内容，文件存在但可能不显示
