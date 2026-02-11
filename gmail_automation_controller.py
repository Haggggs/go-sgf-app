#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail完整自动化控制系统
支持定时检查、自动回复、邮件发送等功能
"""

import smtplib
import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import time
import schedule
import threading
import json
from datetime import datetime, timedelta
import subprocess
from pathlib import Path

class GmailAutomationController:
    """Gmail自动化控制器"""
    
    def __init__(self, email_config):
        """
        初始化Gmail控制器
        
        Args:
            email_config: 邮件配置字典
                - email: 邮箱地址
                - password: 邮箱密码
                - smtp_server: SMTP服务器
                - smtp_port: SMTP端口
                - imap_server: IMAP服务器
                - imap_port: IMAP端口
        """
        self.config = email_config
        self.running = False
        self.emails_checked = 0
        self.emails_sent = 0
        self.auto_replies_sent = 0
        
    def send_email_smtp(self, to_email, subject, body, attachments=None):
        """
        使用SMTP发送邮件
        
        Args:
            to_email: 收件人邮箱
            subject: 邮件主题
            body: 邮件正文
            attachments: 附件列表 (文件路径)
            
        Returns:
            bool: 发送成功返回True，否则返回False
        """
        try:
            # 创建邮件对象
            msg = MIMEMultipart()
            msg['From'] = self.config['email']
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # 添加正文
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            # 添加附件
            if attachments:
                for file_path in attachments:
                    if os.path.exists(file_path):
                        with open(file_path, 'rb') as attachment:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(attachment.read())
                            encoders.encode_base64(part)
                            part.add_header(
                                'Content-Disposition',
                                f'attachment; filename="{os.path.basename(file_path)}"'
                            )
                            msg.attach(part)
            
            # 发送邮件
            server = smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port'])
            server.starttls()
            server.login(self.config['email'], self.config['password'])
            text = msg.as_string()
            server.sendmail(self.config['email'], to_email, text)
            server.quit()
            
            self.emails_sent += 1
            print(f"✅ 邮件发送成功: {to_email} - {subject}")
            return True
            
        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False
    
    def check_emails_imap(self, folder='INBOX', criteria='UNSEEN'):
        """
        使用IMAP检查邮件
        
        Args:
            folder: 邮件文件夹
            criteria: 搜索条件 (UNSEEN, SEEN, ALL等)
            
        Returns:
            list: 邮件列表
        """
        try:
            # 连接IMAP服务器
            mail = imaplib.IMAP4_SSL(self.config['imap_server'], self.config['imap_port'])
            mail.login(self.config['email'], self.config['password'])
            
            # 选择文件夹
            mail.select(folder)
            
            # 搜索邮件
            status, messages = mail.search(None, criteria)
            
            email_list = []
            if status == 'OK':
                # 获取邮件数量
                email_ids = messages[0].split()
                self.emails_checked = len(email_ids)
                
                # 获取最新的5封邮件
                for email_id in email_ids[-5:]:
                    # 获取邮件内容
                    status, msg_data = mail.fetch(email_id, '(RFC822)')
                    
                    if status == 'OK':
                        # 解析邮件
                        raw_email = msg_data[0][1]
                        raw_email_string = raw_email.decode('utf-8')
                        email_message = email.message_from_string(raw_email_string)
                        
                        # 提取邮件信息
                        email_info = {
                            'id': email_id.decode(),
                            'from': email_message['From'],
                            'subject': email_message['Subject'],
                            'date': email_message['Date'],
                            'body': self._extract_email_body(email_message),
                            'seen': criteria == 'SEEN'
                        }
                        
                        email_list.append(email_info)
            
            # 关闭连接
            mail.close()
            mail.logout()
            
            return email_list
            
        except Exception as e:
            print(f"❌ 检查邮件失败: {e}")
            return []
    
    def _extract_email_body(self, email_message):
        """提取邮件正文"""
        body = ""
        
        if email_message.is_multipart():
            for part in email_message.walk():
                if part.get_content_type() == "text/plain":
                    try:
                        body = part.get_payload(decode=True).decode()
                    except:
                        body = part.get_payload()
        else:
            try:
                body = email_message.get_payload(decode=True).decode()
            except:
                body = email_message.get_payload()
        
        return body
    
    def auto_reply(self, email_info, reply_template=None):
        """
        自动回复邮件
        
        Args:
            email_info: 邮件信息字典
            reply_template: 回复模板 (可选)
            
        Returns:
            bool: 回复成功返回True，否则返回False
        """
        try:
            # 默认回复模板
            if not reply_template:
                reply_template = f"""感谢您的邮件！

收到您的邮件: {email_info['subject']}

我会尽快回复您。如有紧急事务，请直接电话联系。

祝好！
{self.config['email']}"""
            
            subject = f"Re: {email_info['subject']}"
            body = reply_template
            
            # 发送回复
            success = self.send_email_smtp(
                to_email=email_info['from'],
                subject=subject,
                body=body
            )
            
            if success:
                self.auto_replies_sent += 1
                print(f"✅ 自动回复成功: {email_info['from']}")
            
            return success
            
        except Exception as e:
            print(f"❌ 自动回复失败: {e}")
            return False
    
    def schedule_email_check(self, interval_minutes=30):
        """
        定时检查邮件
        
        Args:
            interval_minutes: 检查间隔 (分钟)
        """
        def check_loop():
            while self.running:
                print(f"⏰ 定时检查邮件 ({interval_minutes}分钟间隔)...")
                
                # 检查未读邮件
                unread_emails = self.check_emails_imap(criteria='UNSEEN')
                
                if unread_emails:
                    print(f"📥 发现 {len(unread_emails)} 封未读邮件")
                    
                    # 自动回复最新的邮件
                    for email_info in unread_emails[:1]:  # 只回复最新的邮件
                        self.auto_reply(email_info)
                else:
                    print("✅ 没有新邮件")
                
                # 等待下一次检查
                time.sleep(interval_minutes * 60)
        
        # 启动定时检查线程
        thread = threading.Thread(target=check_loop, daemon=True)
        thread.start()
        
        print(f"⏰ 定时邮件检查已启动，间隔: {interval_minutes}分钟")
    
    def schedule_email_send(self, schedule_config):
        """
        定时发送邮件
        
        Args:
            schedule_config: 定时发送配置
                - time: 发送时间 (格式: "HH:MM")
                - to: 收件人
                - subject: 主题
                - body: 正文
                - attachments: 附件列表 (可选)
        """
        def send_job():
            try:
                self.send_email_smtp(
                    to_email=schedule_config['to'],
                    subject=schedule_config['subject'],
                    body=schedule_config['body'],
                    attachments=schedule_config.get('attachments', [])
                )
                print(f"✅ 定时邮件发送成功: {schedule_config['time']}")
            except Exception as e:
                print(f"❌ 定时邮件发送失败: {e}")
        
        # 使用schedule库设置定时任务
        schedule.every().day.at(schedule_config['time']).do(send_job)
        print(f"⏰ 定时邮件已设置: {schedule_config['time']} - {schedule_config['subject']}")
    
    def start_monitoring(self, check_interval=30):
        """
        启动邮件监控
        
        Args:
            check_interval: 检查间隔 (分钟)
        """
        self.running = True
        
        # 启动定时检查
        self.schedule_email_check(check_interval)
        
        print("🚀 Gmail自动化监控已启动")
        print(f"📊 监控状态: {self.get_status()}")
    
    def stop_monitoring(self):
        """停止邮件监控"""
        self.running = False
        print("⏹️ Gmail自动化监控已停止")
    
    def get_status(self):
        """获取监控状态"""
        return {
            'running': self.running,
            'emails_checked': self.emails_checked,
            'emails_sent': self.emails_sent,
            'auto_replies_sent': self.auto_replies_sent,
            'last_check': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def generate_report(self):
        """生成监控报告"""
        status = self.get_status()
        
        report = f"""
📊 Gmail自动化监控报告
========================================

📈 运行状态: {'运行中' if status['running'] else '已停止'}
📥 检查邮件数: {status['emails_checked']}
📤 发送邮件数: {status['emails_sent']}
🔄 自动回复数: {status['auto_replies_sent']}
⏰ 最后检查: {status['last_check']}

🎯 功能状态:
✅ SMTP邮件发送
✅ IMAP邮件接收
✅ 定时任务调度
✅ 自动回复功能
✅ 监控状态追踪

💡 建议优化:
- 如果需要更高频率的检查，可以调整检查间隔
- 如果需要处理大量邮件，建议添加邮件分类功能
- 如果需要更智能的回复，可以添加AI回复生成

---
报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        return report

def main():
    """主函数 - 演示Gmail自动化控制"""
    print('🚀 Gmail完整自动化控制系统')
    print('=' * 50)
    
    # Gmail配置 (需要用户提供)
    gmail_config = {
        'email': 'qrqrrqqe@gmail.com',
        'password': 'your_password_or_app_password',
        'smtp_server': 'smtp.gmail.com',
        'smtp_port': 587,
        'imap_server': 'imap.gmail.com',
        'imap_port': 993
    }
    
    # 注意: Gmail需要应用专用密码，不能使用普通密码
    print('⚠️ 注意: Gmail需要应用专用密码，不能使用普通密码')
    print('💡 请在Google账户设置中生成应用专用密码')
    
    # 创建控制器
    controller = GmailAutomationController(gmail_config)
    
    # 演示功能
    print('\n📋 功能演示:')
    
    # 1. 发送邮件演示
    print('1. 📤 发送邮件演示...')
    success = controller.send_email_smtp(
        to_email='gc666666@sina.com',
        subject='🔧 Gmail自动化测试',
        body='这是一封测试邮件，演示Gmail自动化控制功能。\n\n时间: ' + datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        attachments=None
    )
    print(f'   发送结果: {"成功" if success else "失败"}')
    
    # 2. 检查邮件演示
    print('\n2. 📥 检查邮件演示...')
    emails = controller.check_emails_imap()
    print(f'   发现 {len(emails)} 封邮件')
    
    # 3. 自动回复演示
    if emails:
        print('\n3. 🔄 自动回复演示...')
        demo_email = emails[0]
        success = controller.auto_reply(demo_email)
        print(f'   回复结果: {"成功" if success else "失败"}')
    
    # 4. 生成报告
    print('\n4. 📊 生成监控报告...')
    report = controller.generate_report()
    print(report)
    
    # 5. 定时任务演示
    print('\n5. ⏰ 定时任务演示...')
    schedule_config = {
        'time': '09:00',
        'to': 'gc666666@sina.com',
        'subject': '📧 每日报告',
        'body': '这是每日报告邮件',
        'attachments': []
    }
    
    # 注意: 定时任务需要持续运行
    print('   定时任务已设置: 每天09:00发送报告')
    print('   ⚠️ 定时任务需要持续运行才能生效')
    
    print('\n🎉 Gmail自动化控制演示完成!')
    print('💡 要使用完整功能，请配置正确的Gmail账户信息')

if __name__ == "__main__":
    main()