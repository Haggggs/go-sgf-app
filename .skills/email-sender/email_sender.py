#!/usr/bin/env python3
"""
Email Sender - 使用Gmail SMTP发送邮件
"""

import smtplib
import argparse
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.application import MIMEApplication

# Gmail配置
GMAIL_SENDER = "qrqrrqqe@gmail.com"
GMAIL_PASSWORD = "btyk xful jmmd olzk"

# 默认收件人
DEFAULT_TO = "gc666666@sina.com"

def send_email(to: str, subject: str, body: str, attachments: list = None) -> bool:
    """
    发送邮件
    
    Args:
        to: 收件人邮箱
        subject: 邮件主题
        body: 邮件正文
        attachments: 附件路径列表
    
    Returns:
        bool: 是否发送成功
    """
    try:
        msg = MIMEMultipart()
        msg['From'] = GMAIL_SENDER
        msg['To'] = to
        msg['Subject'] = subject
        
        # 添加正文
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 添加附件
        if attachments:
            for filepath in attachments:
                if not os.path.exists(filepath):
                    print(f"⚠️ 文件不存在: {filepath}")
                    continue
                
                filename = os.path.basename(filepath)
                ext = os.path.splitext(filepath)[1].lower()
                
                with open(filepath, 'rb') as f:
                    if ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp']:
                        part = MIMEImage(f.read())
                    elif ext == '.pdf':
                        part = MIMEApplication(f.read(), 'pdf')
                    else:
                        part = MIMEApplication(f.read())
                    
                    part.add_header('Content-Disposition', 'attachment', filename=filename)
                    msg.attach(part)
        
        # 发送邮件
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL_SENDER, GMAIL_PASSWORD)
        server.sendmail(GMAIL_SENDER, to, msg.as_string())
        server.quit()
        
        print(f"✅ 邮件已发送到: {to}")
        return True
        
    except Exception as e:
        print(f"❌ 发送失败: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description='发送Gmail邮件')
    parser.add_argument('--to', default=DEFAULT_TO, help='收件人邮箱')
    parser.add_argument('--subject', required=True, help='邮件主题')
    parser.add_argument('--body', required=True, help='邮件正文')
    parser.add_argument('--attachment', '-a', nargs='*', help='附件路径')
    
    args = parser.parse_args()
    
    send_email(
        to=args.to,
        subject=args.subject,
        body=args.body,
        attachments=args.attachment
    )

if __name__ == '__main__':
    main()
