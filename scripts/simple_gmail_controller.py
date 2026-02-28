#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
单邮箱Gmail自动化简化控制器
专门针对单个邮箱账户的实用自动化需求
"""

import smtplib
import imaplib
import email
import time
import schedule
import threading
from datetime import datetime, timedelta
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import json
import os

class SimpleGmailController:
    """简化的Gmail自动化控制器 - 单邮箱版本"""
    
    def __init__(self, email_config):
        """
        初始化简化控制器
        
        Args:
            email_config: 邮箱配置
                - email: 邮箱地址
                - password: 邮箱密码或应用专用密码
        """
        self.config = email_config
        self.running = False
        self.stats = {
            'emails_sent': 0,
            'emails_checked': 0,
            'auto_replies_sent': 0,
            'last_check': None,
            'last_error': None
        }
        
        # 回复模板
        self.reply_templates = {
            'urgent': "收到紧急邮件，我会尽快回复您！",
            'question': "感谢您的提问，我会尽快回复！",
            'help': "收到您的求助信息，我会尽快处理！",
            'meeting': "收到会议邀请，我会查看日程后回复！",
            'default': "收到您的邮件，感谢您的联系！"
        }
        
    def send_email(self, to_email, subject, body, attachments=None):
        """
        发送邮件（简化版）
        
        Args:
            to_email: 收件人邮箱
            subject: 邮件主题
            body: 邮件正文
            attachments: 附件列表（可选）
            
        Returns:
            bool: 发送成功返回True
        """
        try:
            # 创建邮件
            msg = MIMEMultipart()
            msg['From'] = self.config['email']
            msg['To'] = to_email
            msg['Subject'] = subject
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
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(self.config['email'], self.config['password'])
            server.send_message(msg)
            server.quit()
            
            self.stats['emails_sent'] += 1
            self.stats['last_error'] = None
            return True
            
        except Exception as e:
            error_msg = f"发送失败: {str(e)}"
            self.stats['last_error'] = error_msg
            print(f"❌ {error_msg}")
            return False
    
    def check_emails(self, folder='inbox', criteria='UNSEEN'):
        """
        检查新邮件
        
        Args:
            folder: 邮件文件夹
            criteria: 搜索条件 (UNSEEN, SEEN, ALL)
            
        Returns:
            dict: 邮件信息
        """
        try:
            # 连接服务器
            mail = imaplib.IMAP4_SSL('imap.gmail.com', 993)
            mail.login(self.config['email'], self.config['password'])
            mail.select(folder)
            
            # 搜索邮件
            status, messages = mail.search(None, criteria)
            
            email_list = []
            if status == 'OK':
                email_ids = messages[0].split()
                self.stats['emails_checked'] = len(email_ids)
                
                # 获取最新的3封邮件
                for email_id in email_ids[-3:]:
                    status, msg_data = mail.fetch(email_id, '(RFC822)')
                    
                    if status == 'OK':
                        raw_email = msg_data[0][1]
                        email_message = email.message_from_bytes(raw_email)
                        
                        email_info = {
                            'id': email_id.decode(),
                            'from': email_message['From'],
                            'subject': email_message['Subject'],
                            'date': email_message['Date'],
                            'body': self._extract_email_body(email_message),
                            'unseen': criteria == 'UNSEEN'
                        }
                        
                        email_list.append(email_info)
            
            # 关闭连接
            mail.close()
            mail.logout()
            
            self.stats['last_check'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            return email_list
            
        except Exception as e:
            error_msg = f"检查邮件失败: {str(e)}"
            self.stats['last_error'] = error_msg
            print(f"❌ {error_msg}")
            return []
    
    def _extract_email_body(self, email_message):
        """提取邮件正文"""
        body = ""
        
        if email_message.is_multipart():
            for part in email_message.walk():
                if part.get_content_type() == "text/plain":
                    try:
                        charset = part.get_content_charset() or 'utf-8'
                        body = part.get_payload(decode=True).decode(charset, errors='ignore')
                        break
                    except:
                        body = part.get_payload()
                        break
        else:
            try:
                charset = email_message.get_content_charset() or 'utf-8'
                body = email_message.get_payload(decode=True).decode(charset, errors='ignore')
            except:
                body = email_message.get_payload()
        
        return body
    
    def auto_reply(self, email_info):
        """
        自动回复邮件
        
        Args:
            email_info: 邮件信息
            
        Returns:
            bool: 回复成功返回True
        """
        try:
            body = email_info['body'].lower()
            
            # 根据内容选择回复模板
            reply_text = self.reply_templates['default']
            
            if 'urgent' in body or '紧急' in body:
                reply_text = self.reply_templates['urgent']
            elif 'question' in body or '问题' in body or '问' in body:
                reply_text = self.reply_templates['question']
            elif 'help' in body or '帮助' in body or '求助' in body:
                reply_text = self.reply_templates['help']
            elif 'meeting' in body or '会议' in body or 'meet' in body:
                reply_text = self.reply_templates['meeting']
            
            # 构建回复内容
            reply_subject = f"Re: {email_info['subject']}"
            reply_body = f"""{reply_text}

---
原始邮件主题: {email_info['subject']}
发件人: {email_info['from']}
时间: {email_info['date']}

此邮件为自动回复，如有紧急事务请直接电话联系。"""
            
            # 发送回复
            success = self.send_email(
                to_email=email_info['from'],
                subject=reply_subject,
                body=reply_body
            )
            
            if success:
                self.stats['auto_replies_sent'] += 1
                print(f"✅ 自动回复成功: {email_info['from']}")
            
            return success
            
        except Exception as e:
            error_msg = f"自动回复失败: {str(e)}"
            self.stats['last_error'] = error_msg
            print(f"❌ {error_msg}")
            return False
    
    def schedule_email_check(self, interval_minutes=30):
        """
        定时检查邮件
        
        Args:
            interval_minutes: 检查间隔（分钟）
        """
        def check_task():
            while self.running:
                print(f"⏰ 定时检查邮件...")
                
                # 检查未读邮件
                unread_emails = self.check_emails(criteria='UNSEEN')
                
                if unread_emails:
                    print(f"📥 发现 {len(unread_emails)} 封未读邮件")
                    
                    # 自动回复最新的邮件
                    for email_info in unread_emails[:1]:  # 只回复最新的
                        self.auto_reply(email_info)
                else:
                    print("✅ 没有新邮件")
                
                # 等待下一次检查
                time.sleep(interval_minutes * 60)
        
        # 启动定时任务线程
        thread = threading.Thread(target=check_task, daemon=True)
        thread.start()
        
        print(f"⏰ 定时邮件检查已启动，间隔: {interval_minutes}分钟")
    
    def schedule_email_send(self, schedule_config):
        """
        定时发送邮件
        
        Args:
            schedule_config: 定时发送配置
                - time: 发送时间 (HH:MM)
                - to: 收件人
                - subject: 主题
                - body: 正文
        """
        def send_task():
            try:
                self.send_email(
                    to_email=schedule_config['to'],
                    subject=schedule_config['subject'],
                    body=schedule_config['body']
                )
                print(f"✅ 定时邮件发送成功: {schedule_config['time']}")
            except Exception as e:
                print(f"❌ 定时邮件发送失败: {e}")
        
        # 设置定时任务
        schedule.every().day.at(schedule_config['time']).do(send_task)
        print(f"⏰ 定时邮件已设置: {schedule_config['time']} - {schedule_config['subject']}")
    
    def start_monitoring(self, check_interval=30):
        """
        启动监控
        
        Args:
            check_interval: 检查间隔（分钟）
        """
        self.running = True
        
        # 启动定时检查
        self.schedule_email_check(check_interval)
        
        print("🚀 简化Gmail监控已启动")
        self.print_status()
    
    def stop_monitoring(self):
        """停止监控"""
        self.running = False
        print("⏹️ 简化Gmail监控已停止")
    
    def print_status(self):
        """打印状态信息"""
        print("\n📊 当前状态:")
        print(f"✅ 运行状态: {'运行中' if self.running else '已停止'}")
        print(f"📤 发送邮件: {self.stats['emails_sent']} 封")
        print(f"📥 检查邮件: {self.stats['emails_checked']} 封")
        print(f"🔄 自动回复: {self.stats['auto_replies_sent']} 封")
        print(f"⏰ 最后检查: {self.stats['last_check'] or '从未'}")
        if self.stats['last_error']:
            print(f"❌ 最后错误: {self.stats['last_error']}")
    
    def generate_report(self):
        """生成简化报告"""
        return f"""
📊 简化Gmail自动化报告
========================================

📈 运行状态: {'运行中' if self.running else '已停止'}
📥 检查邮件数: {self.stats['emails_checked']} 封
📤 发送邮件数: {self.stats['emails_sent']} 封
🔄 自动回复数: {self.stats['auto_replies_sent']} 封
⏰ 最后检查: {self.stats['last_check'] or '从未'}
❌ 最后错误: {self.stats['last_error'] or '无'}

🎯 功能状态:
✅ SMTP邮件发送
✅ IMAP邮件接收
✅ 定时任务调度
✅ 自动回复功能
✅ 状态监控

💡 简化特性:
✅ 专注单邮箱
✅ 零配置使用
✅ 快速启动
✅ 易于维护

---
报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

def demo_usage():
    """演示用法"""
    print('🎯 简化Gmail自动化控制器演示')
    print('=' * 50)
    
    # 配置邮箱
    config = {
        'email': 'qrqrrqqe@gmail.com',
        'password': 'your_app_password'  # 需要应用专用密码
    }
    
    # 创建控制器
    controller = SimpleGmailController(config)
    
    # 演示1: 发送邮件
    print('\n1. 📤 演示邮件发送...')
    success = controller.send_email(
        to_email='gc666666@sina.com',
        subject='🎯 简化版Gmail测试',
        body='这是一封测试邮件，演示简化版Gmail自动化功能。\n\n时间: ' + datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    )
    print(f'   发送结果: {"成功" if success else "失败"}')
    
    # 演示2: 检查邮件
    print('\n2. 📥 演示邮件检查...')
    emails = controller.check_emails()
    print(f'   发现邮件: {len(emails)} 封')
    
    # 演示3: 自动回复
    if emails:
        print('\n3. 🔄 演示自动回复...')
        demo_email = emails[0]
        success = controller.auto_reply(demo_email)
        print(f'   回复结果: {"成功" if success else "失败"}')
    
    # 演示4: 生成报告
    print('\n4. 📊 演示报告生成...')
    report = controller.generate_report()
    print(report)
    
    print('\n🎉 简化版演示完成!')
    print('💡 配置正确的密码即可使用完整功能')

if __name__ == "__main__":
    demo_usage()