#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gmail密码更新测试脚本
测试最新16位密码配置
"""

import json
import smtplib
from datetime import datetime

def test_gmail_config():
    """测试Gmail配置"""
    print("🔐 Gmail密码配置测试")
    print("=" * 50)
    print("测试时间:", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    print("=" * 50)
    
    # 加载最新配置
    config_file = "/Users/galthran2027/.openclaw/workspace/skills/email-sender/config/gmail_latest_config.json"
    
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print("✅ 配置文件加载成功")
        print(f"📧 Gmail账户: {config['smtp_settings']['username']}")
        print(f"🔐 16位密码: {config['smtp_settings']['password']}")
        print(f"🌐 SMTP服务器: {config['smtp_settings']['smtp_server']}")
        print(f"🔒 加密方式: TLS")
        print(f"📬 收件人: {config['recipient_email']}")
        print(f"📅 更新时间: {config['password_updated_time']}")
        
        # 测试SMTP连接
        print("\n🚀 测试SMTP连接...")
        try:
            smtp_server = smtplib.SMTP(config['smtp_settings']['smtp_server'], config['smtp_settings']['smtp_port'])
            smtp_server.starttls()
            smtp_server.login(
                config['smtp_settings']['username'], 
                config['smtp_settings']['password']
            )
            smtp_server.quit()
            
            print("✅ SMTP连接测试成功！")
            print("🎉 16位密码配置正确，可以正常发送邮件！")
            
            return True
            
        except smtplib.SMTPAuthenticationError as e:
            print(f"❌ SMTP认证失败: {e}")
            print("⚠️ 请检查16位密码是否正确")
            return False
        except Exception as e:
            print(f"❌ SMTP连接失败: {e}")
            return False
            
    except Exception as e:
        print(f"❌ 配置文件加载失败: {e}")
        return False

def show_config_summary():
    """显示配置摘要"""
    print("\n📋 配置摘要:")
    print("=" * 40)
    print("🔐 16位密码: btyk xful jmmd olzk")
    print("📧 Gmail账户: qrqrrqqe@gmail.com")
    print("👤 收件人: gc666666@sina.com")
    print("🌐 SMTP: smtp.gmail.com:587 (TLS)")
    print("📁 配置文件: gmail_latest_config.json")
    print("🚀 发送脚本: voice_email_template.py")
    print("=" * 40)

if __name__ == "__main__":
    print("🎵 Gmail密码更新验证器")
    print("=" * 60)
    print("🔐 验证最新16位密码配置")
    print("📧 测试Gmail SMTP连接")
    print("🚀 准备发送语音邮件")
    print("=" * 60)
    
    success = test_gmail_config()
    show_config_summary()
    
    if success:
        print("\n🎉 ✅ 密码验证成功！")
        print("💫 现在可以使用 voice_email_template.py 发送语音邮件")
        print("🎵 语音邮件将发送到 gc666666@sina.com")
    else:
        print("\n❌ 密码验证失败")
        print("⚠️ 请检查Gmail应用专用密码是否正确")