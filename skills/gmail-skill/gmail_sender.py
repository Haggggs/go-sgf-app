#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail邮件发送器核心模块
支持文本邮件、附件发送、中文内容等功能
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header
from datetime import datetime
import logging

class GmailSender:
    """Gmail邮件发送器"""
    
    def __init__(self, email, password, smtp_server='smtp.gmail.com', smtp_port=587):
        """
        初始化邮件发送器
        
        Args:
            email: Gmail邮箱地址
            password: Gmail应用专用密码
            smtp_server: SMTP服务器地址
            smtp_port: SMTP端口
        """
        self.email = email
        self.password = password
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.logger = self._setup_logger()
        
    def _setup_logger(self):
        """设置日志记录"""
        logger = logging.getLogger('GmailSender')
        logger.setLevel(logging.INFO)
        
        # 创建控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # 创建格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        
        # 添加处理器
        logger.addHandler(console_handler)
        
        return logger
    
    def send_email(self, to, subject, body, attachments=None, cc=None, bcc=None):
        """
        发送邮件
        
        Args:
            to: 收件人邮箱地址
            subject: 邮件主题
            body: 邮件正文
            attachments: 附件文件路径列表（可选）
            cc: 抄送邮箱地址列表（可选）
            bcc: 密送邮箱地址列表（可选）
            
        Returns:
            bool: 发送成功返回True，否则返回False
        """
        try:
            self.logger.info(f"开始发送邮件到: {to}")
            self.logger.info(f"邮件主题: {subject}")
            
            # 创建邮件对象
            msg = MIMEMultipart()
            msg['From'] = self.email
            msg['To'] = to
            msg['Subject'] = Header(subject, 'utf-8')
            
            # 添加抄送和密送
            if cc:
                msg['Cc'] = ', '.join(cc)
            if bcc:
                msg['Bcc'] = ', '.join(bcc)
            
            # 添加邮件正文
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            # 添加附件
            if attachments:
                self.logger.info(f"添加 {len(attachments)} 个附件")
                for attachment_path in attachments:
                    if os.path.exists(attachment_path):
                        self._add_attachment(msg, attachment_path)
                    else:
                        self.logger.warning(f"附件文件不存在: {attachment_path}")
            
            # 发送邮件
            self._send_message(msg, [to] + (cc or []) + (bcc or []))
            
            self.logger.info("邮件发送成功")
            return True
            
        except Exception as e:
            self.logger.error(f"邮件发送失败: {str(e)}")
            return False
    
    def _add_attachment(self, msg, file_path):
        """
        添加附件到邮件
        
        Args:
            msg: 邮件对象
            file_path: 附件文件路径
        """
        filename = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)
        
        with open(file_path, 'rb') as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            
            # 处理中文文件名
            try:
                encoded_filename = Header(filename, 'utf-8').encode()
            except:
                encoded_filename = filename
            
            part.add_header(
                'Content-Disposition',
                f'attachment; filename="{encoded_filename}"'
            )
            
            msg.attach(part)
            
        self.logger.info(f"附件添加成功: {filename} ({file_size} bytes)")
    
    def _send_message(self, msg, recipients):
        """
        发送邮件消息
        
        Args:
            msg: 邮件对象
            recipients: 收件人列表
        """
        try:
            # 创建SMTP连接
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            
            # 登录
            server.login(self.email, self.password)
            
            # 发送邮件
            text = msg.as_string()
            server.sendmail(self.email, recipients, text)
            
            # 关闭连接
            server.quit()
            
            self.logger.info(f"邮件已发送给 {len(recipients)} 个收件人")
            
        except Exception as e:
            self.logger.error(f"发送邮件时发生错误: {str(e)}")
            raise
    
    def send_bulk_email(self, recipients, subject, body, attachments=None):
        """
        批量发送邮件
        
        Args:
            recipients: 收件人列表
            subject: 邮件主题
            body: 邮件正文
            attachments: 附件文件路径列表（可选）
            
        Returns:
            dict: 发送结果统计
        """
        results = {
            'total': len(recipients),
            'success': 0,
            'failed': 0,
            'failed_recipients': []
        }
        
        self.logger.info(f"开始批量发送邮件，共 {len(recipients)} 个收件人")
        
        for recipient in recipients:
            try:
                success = self.send_email(
                    to=recipient,
                    subject=subject,
                    body=body,
                    attachments=attachments
                )
                
                if success:
                    results['success'] += 1
                    self.logger.info(f"成功发送邮件给: {recipient}")
                else:
                    results['failed'] += 1
                    results['failed_recipients'].append(recipient)
                    self.logger.error(f"发送邮件失败给: {recipient}")
                    
            except Exception as e:
                results['failed'] += 1
                results['failed_recipients'].append(recipient)
                self.logger.error(f"发送邮件给 {recipient} 时发生错误: {str(e)}")
        
        self.logger.info(f"批量发送完成: 成功 {results['success']}, 失败 {results['failed']}")
        return results
    
    def send_template_email(self, to, template_name, template_data, attachments=None):
        """
        使用模板发送邮件
        
        Args:
            to: 收件人邮箱地址
            template_name: 模板文件名
            template_data: 模板数据字典
            attachments: 附件文件路径列表（可选）
            
        Returns:
            bool: 发送成功返回True，否则返回False
        """
        try:
            # 读取模板文件
            template_path = os.path.join(os.path.dirname(__file__), 'templates', template_name)
            
            if not os.path.exists(template_path):
                self.logger.error(f"模板文件不存在: {template_path}")
                return False
            
            with open(template_path, 'r', encoding='utf-8') as f:
                template_content = f.read()
            
            # 替换模板变量
            email_body = template_content.format(**template_data)
            
            # 从模板中提取主题
            subject = template_data.get('subject', '无主题邮件')
            
            self.logger.info(f"使用模板发送邮件: {template_name}")
            return self.send_email(to, subject, email_body, attachments)
            
        except Exception as e:
            self.logger.error(f"使用模板发送邮件失败: {str(e)}")
            return False
    
    def get_email_status(self):
        """
        获取邮件发送器状态
        
        Returns:
            dict: 状态信息
        """
        return {
            'email': self.email,
            'smtp_server': self.smtp_server,
            'smtp_port': self.smtp_port,
            'status': 'ready'
        }
    
    def test_connection(self):
        """
        测试SMTP连接
        
        Returns:
            bool: 连接成功返回True，否则返回False
        """
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email, self.password)
            server.quit()
            
            self.logger.info("SMTP连接测试成功")
            return True
            
        except Exception as e:
            self.logger.error(f"SMTP连接测试失败: {str(e)}")
            return False


# 使用示例和测试
def main():
    """主函数 - 演示使用方法"""
    print("🚀 Gmail邮件发送器演示")
    print("=" * 50)
    
    # 配置信息（请替换为你的实际信息）
    email = 'qrqrrqqe@gmail.com'
    password = 'fqrg oyet rrem xjmu'
    
    # 创建发送器
    sender = GmailSender(email, password)
    
    print(f"📧 邮箱: {email}")
    print(f"🔐 密码: {password}")
    print()
    
    # 测试连接
    print("🔗 测试SMTP连接...")
    if sender.test_connection():
        print("✅ 连接测试成功")
    else:
        print("❌ 连接测试失败")
        return
    
    print()
    
    # 发送简单邮件
    print("📤 发送简单邮件...")
    success = sender.send_email(
        to='gc666666@sina.com',
        subject='🎉 Gmail技能演示邮件',
        body=f'''这是一演示Gmail邮件发送技能的测试邮件。

【技能特性】
✅ 支持文本邮件发送
✅ 支持附件添加
✅ 支持中文内容
✅ 支持批量发送
✅ 支持邮件模板
✅ 完善的错误处理

【技术特点】
🔒 SMTP + TLS加密
📊 UTF-8编码支持
🛡️ 完善的日志记录
⚡ 高效的批量处理

【使用方法】
from gmail_sender import GmailSender

sender = GmailSender('your_email@gmail.com', 'your_app_password')
sender.send_email('recipient@example.com', '主题', '正文')

---
这是Gmail邮件发送技能的演示邮件
技能已保存到: skills/gmail-skill/
'''
    )
    
    if success:
        print("✅ 邮件发送成功")
    else:
        print("❌ 邮件发送失败")
    
    print()
    
    # 显示状态
    print("📊 发送器状态:")
    status = sender.get_email_status()
    for key, value in status.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()