#!/bin/bash
# 每日建议 Cron脚本
# 每天 00:15 执行

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# 生成建议并发送
python3 << 'EOF'
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")

suggestions = f"""
## 📅 今晚建议 ({today})

---

### 🦞 Devi 的建议

1. **自动化工作流**: 建立每日报表自动生成，减少重复劳动
2. **知识库建设**: 整理开发过程中的经验教训，形成可复用文档
3. **跨技能整合**: 探索AI能力与自动化工具的更多结合点

---

### 💻 阿毛的建议

1. **代码质量提升**: 引入自动化测试，提高围棋App稳定性
2. **学习新技术**: 关注WebAssembly和Rust在前端的应用潜力
3. **性能优化**: 研究React 19新特性，优化棋盘渲染性能

---

### 🐕 阿狗的建议

1. **睡眠追踪**: 建议您开始记录睡眠数据，我可以分析睡眠质量趋势
2. **运动监测**: 结合Apple Watch数据，建立更精准的运动强度建议
3. **饮食日志**: 建议每餐拍照记录，便于营养分析和改进建议

---

晚安小小老大！🌙
"""

# 发送邮件
sender = "qrqrrqqe@gmail.com"
password = "btyk xful jmmd olzk"
receiver = "gc666666@sina.com"

msg = MIMEMultipart()
msg['From'] = sender
msg['To'] = receiver
msg['Subject'] = f"每日建议 - {today}"

msg.attach(MIMEText(suggestions, 'plain', 'utf-8'))

try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, receiver, msg.as_string())
    server.quit()
    print("✅ 每日建议已发送")
except Exception as e:
    print(f"❌ 发送失败: {e}")
EOF
