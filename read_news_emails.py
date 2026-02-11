#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
邮件读取工具
专门用于读取和解码Gmail邮件
"""

import imaplib
import email
from email.header import decode_header
import re

def decode_email_header(header):
    """解码邮件头"""
    if not header:
        return "无主题"
    
    try:
        # 如果是字节类型，先解码
        if isinstance(header, bytes):
            header = header.decode('utf-8', errors='ignore')
        
        # 使用decode_header解码
        decoded_parts = decode_header(header)
        
        # 合并解码后的部分
        subject_parts = []
        for part, encoding in decoded_parts:
            if isinstance(part, bytes):
                try:
                    part = part.decode(encoding or 'utf-8')
                except:
                    part = part.decode('utf-8', errors='ignore')
            subject_parts.append(part)
        
        return ''.join(subject_parts)
    except:
        return str(header)

def read_news_emails():
    """读取新闻相关邮件"""
    try:
        # 连接到Gmail IMAP服务器
        mail = imaplib.IMAP4_SSL('imap.gmail.com')
        
        # 登录
        email_account = 'qrqrrqqe@gmail.com'
        email_password = 'fqrg oyet rrem xjmu'
        
        mail.login(email_account, email_password)
        mail.select('inbox')
        
        print("🔍 正在搜索邮件...")
        
        # 获取所有邮件
        status, messages = mail.search(None, 'ALL')
        
        if status == 'OK' and messages[0]:
            email_ids = messages[0].split()
            print(f"📧 邮箱中共有 {len(email_ids)} 封邮件")
            
            # 查找新闻相关的邮件
            news_emails = []
            
            for email_id in email_ids:
                status, msg_data = mail.fetch(email_id, '(RFC822)')
                
                if status == 'OK':
                    raw_email = msg_data[0][1]
                    email_message = email.message_from_bytes(raw_email)
                    
                    # 解码主题
                    subject = decode_email_header(email_message['Subject'])
                    
                    # 检查是否包含新闻相关关键词
                    news_keywords = ['新闻', 'news', '每日', 'morning', '总结', '汇总', '日报']
                    is_news_email = any(keyword.lower() in subject.lower() for keyword in news_keywords)
                    
                    if is_news_email:
                        news_emails.append({
                            'id': email_id,
                            'subject': subject,
                            'from': decode_email_header(email_message['From']),
                            'date': decode_email_header(email_message['Date']),
                            'message': email_message
                        })
            
            print(f"🎯 找到 {len(news_emails)} 封新闻相关邮件")
            
            # 按时间排序并显示最新的新闻邮件
            news_emails.sort(key=lambda x: x['id'], reverse=True)
            
            for i, news_email in enumerate(news_emails[:2]):  # 显示最新的2封
                print(f"\n📖 新闻邮件 {i+1}:")
                print("=" * 60)
                print(f"📧 主题: {news_email['subject']}")
                print(f"👤 发件人: {news_email['from']}")
                print(f"📅 时间: {news_email['date']}")
                print(f"🆔 邮件ID: {news_email['id'].decode()}")
                
                # 获取邮件正文
                print(f"\n📝 邮件正文:")
                print("-" * 40)
                
                try:
                    if news_email['message'].is_multipart():
                        for part in news_email['message'].walk():
                            content_type = part.get_content_type()
                            if content_type == 'text/plain':
                                try:
                                    body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                                    print(body)
                                    break
                                except:
                                    continue
                    else:
                        body = news_email['message'].get_payload(decode=True).decode('utf-8', errors='ignore')
                        print(body)
                except Exception as e:
                    print(f"❌ 无法读取邮件正文: {e}")
                
                print("=" * 60)
            
            # 如果没有找到新闻邮件，显示所有邮件的概览
            if not news_emails:
                print("\n📧 没有找到新闻相关邮件，显示所有邮件:")
                for i, email_id in enumerate(email_ids[-5:]):  # 最新5封
                    status, msg_data = mail.fetch(email_id, '(RFC822)')
                    
                    if status == 'OK':
                        raw_email = msg_data[0][1]
                        email_message = email.message_from_bytes(raw_email)
                        
                        subject = decode_email_header(email_message['Subject'])
                        from_addr = decode_email_header(email_message['From'])
                        date = decode_email_header(email_message['Date'])
                        
                        print(f"\n{i+1}. 📧 主题: {subject}")
                        print(f"   👤 发件人: {from_addr}")
                        print(f"   📅 时间: {date}")
                        print(f"   📝 预览: {subject[:80]}...")
        
        mail.logout()
        
    except Exception as e:
        print(f"❌ 读取邮件失败: {e}")
        print("可能的原因:")
        print("  1. 邮箱密码错误")
        print("  2. 需要启用应用专用密码")
        print("  3. IMAP访问未启用")
        print("  4. 网络连接问题")

if __name__ == "__main__":
    read_news_emails()