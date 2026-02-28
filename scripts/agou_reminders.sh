#!/bin/bash
# 阿狗健康提醒 Cron脚本

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

python3 << 'EOF'
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

now = datetime.now()
time = now.hour

if time == 7:
    subject = "🌅 早安！早餐拍照提醒"
    body = """小小老大早安！

🍳 早餐时间到！

今日提醒:
- 早餐拍照记录
- 测量血压心率
- 称重记录

祝您今天精神满满！"""
elif time == 12:
    subject = "🌞 午安！午餐拍照提醒"
    body = """小小老大午安！

🍜 午餐时间到！

今日提醒:
- 午餐拍照记录
- 饭后适当运动

好好享用午餐！"""
elif time == 18:
    subject = "🌆 傍晚了！晚餐拍照提醒"
    body = """小小老大小心！

🍽️ 晚餐时间到！

今日提醒:
- 晚餐拍照记录
- 晚餐不宜太晚
- 20:00 运动时间

祝您晚餐愉快！"""
elif time == 23:
    subject = "🌙 晚安！睡眠记录提醒"
    body = """小小老大晚安！

😴 睡眠时间到！

今日提醒:
- 记录入睡时间
- 记录起床时间
- 睡眠质量评分

祝您有个好梦！"""
else:
    exit(0)

sender = "qrqrrqqe@gmail.com"
password = "btyk xful jmmd olzk"
receiver = "gc666666@sina.com"

msg = MIMEMultipart()
msg['From'] = sender
msg['To'] = receiver
msg['Subject'] = subject
msg.attach(MIMEText(body, 'plain', 'utf-8'))

try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, receiver, msg.as_string())
    server.quit()
    print(f"✅ {subject} 已发送")
except Exception as e:
    print(f"❌ 发送失败: {e}")
EOF
