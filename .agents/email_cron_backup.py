#!/usr/bin/env python3
"""Email cron results to user as backup"""
import smtplib
import sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Config
TO_EMAIL = "gc666666@sina.com"
FROM_EMAIL = "qrqrrqqe@gmail.com"
APP_PASSWORD = "btyk xful jmmd olzk"

def send_email(subject, body):
    msg = MIMEMultipart()
    msg["From"] = FROM_EMAIL
    msg["To"] = TO_EMAIL
    msg["Subject"] = f"[Cron] {subject}"
    msg.attach(MIMEText(body, "plain", "utf-8"))
    
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(FROM_EMAIL, APP_PASSWORD)
        server.sendmail(FROM_EMAIL, TO_EMAIL, msg.as_string())
        server.quit()
        print(f"✅ 邮件已发送: {subject}")
    except Exception as e:
        print(f"❌ 发送失败: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: email_cron.py <subject> <body>")
        sys.exit(1)
    send_email(sys.argv[1], sys.argv[2])
