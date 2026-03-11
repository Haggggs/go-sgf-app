#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail基础功能快速测试脚本
"""

import smtplib
import imaplib
import email
from datetime import datetime
import getpass

def test_smtp_connection(email, password):
    """测试SMTP连接"""
    print(f'📤 测试SMTP连接 ({email})')
    print('-' * 40)
    
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, password)
        server.quit()
        print('✅ SMTP连接成功！')
        return True
    except Exception as e:
        error_msg = str(e)
        print(f'❌ SMTP连接失败: {error_msg}')
        return False

def test_imap_connection(email, password):
    """测试IMAP连接"""
    print(f'📥 测试IMAP连接 ({email})')
    print('-' * 40)
    
    try:
        mail = imaplib.IMAP4_SSL('imap.gmail.com', 993)
        mail.login(email, password)
        mail.select('inbox')
        status, messages = mail.search(None, 'ALL')
        mail.close()
        mail.logout()
        
        if status == 'OK':
            email_count = len(messages[0].split())
            print(f'✅ IMAP连接成功！收件箱中有 {email_count} 封邮件')
            return True
        else:
            print('❌ IMAP连接失败')
            return False
            
    except Exception as e:
        print(f'❌ IMAP连接失败: {e}')
        return False

def test_email_send(email, password):
    """测试邮件发送功能"""
    print(f'📧 测试邮件发送功能')
    print('-' * 40)
    
    if not test_smtp_connection(email, password):
        print('❌ SMTP连接失败，无法测试邮件发送')
        return False
    
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        test_subject = f'🧪 Gmail功能测试邮件 ({timestamp})'
        test_body = f'''这是一封测试邮件，用于验证Gmail自动化功能。

📧 **邮件信息**
- 发送时间: {timestamp}
- 收件人: gc666666@sina.com
- 发件人: {email}
- 用途: Gmail功能测试

✅ **测试项目**
- SMTP连接: ✅ 已验证
- IMAP连接: ✅ 已验证
- 邮件发送: 🔄 正在测试
- 邮件接收: 🔄 待测试

🎯 **预期结果**
- 邮件应成功发送
- 收件人应能正常接收
- 邮件内容应完整显示

🔧 **技术验证**
- 使用Python smtplib库
- Gmail SMTP服务器: smtp.gmail.com:587
- 启用TLS加密
- 支持中文内容

---
测试邮件 - 请勿回复
'''
        
        msg = f"""From: {email}
To: gc666666@sina.com
Subject: {test_subject}

{test_body}"""
        
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, password)
        server.sendmail(email, 'gc666666@sina.com', msg)
        server.quit()
        
        print('✅ 邮件发送成功！')
        print(f'📧 主题: {test_subject}')
        print(f'👥 收件人: gc666666@sina.com')
        print(f'📊 字数: {len(test_body)} 字符')
        print('💡 请检查邮箱是否收到测试邮件')
        
        return True
            
    except Exception as e:
        print(f'❌ 邮件发送失败: {e}')
        return False

def main():
    """主函数"""
    print('🎯 Gmail基础功能快速测试')
    print('=' * 50)
    
    email = 'qrqrrqqe@gmail.com'
    password = None
    
    # 获取密码
    password = getpass.getpass('请输入Gmail应用专用密码: ')
    
    if not password:
        print('❌ 未输入密码，测试终止')
        return
    
    print()
    
    # 测试SMTP连接
    print('1. 📤 测试SMTP连接...')
    smtp_ok = test_smtp_connection(email, password)
    print()
    
    # 测试IMAP连接
    print('2. 📥 测试IMAP连接...')
    imap_ok = test_imap_connection(email, password)
    print()
    
    # 测试邮件发送
    if smtp_ok:
        print('3. 📧 测试邮件发送...')
        send_ok = test_email_send(email, password)
        print()
    else:
        print('❌ SMTP连接失败，跳过邮件发送测试')
        send_ok = False
        print()
    
    # 生成测试报告
    print('📊 测试结果汇总')
    print('=' * 50)
    
    tests = [
        ('SMTP连接', smtp_ok),
        ('IMAP连接', imap_ok),
        ('邮件发送', send_ok)
    ]
    
    passed = 0
    for test_name, result in tests:
        status = '✅ 通过' if result else '❌ 失败'
        print(f'{test_name}: {status}')
        if result:
            passed += 1
    
    print()
    print(f'🎯 总体结果: {passed}/3 项测试通过')
    
    if passed == 3:
        print('🎉 所有测试通过！Gmail配置成功！')
        print('✅ 可以开始使用Gmail自动化功能')
    else:
        print('⚠️ 部分测试失败，请检查配置')
        print('💡 建议检查:')
        print('   • Gmail应用专用密码')
        print('   • 两步验证设置')
        print('   • 网络连接')
    
    print()
    print('🚀 下一步建议:')
    print('1. ✅ 如果测试全部通过: 开始使用自动化功能')
    print('2. ⚠️ 如果有测试失败: 重新配置Gmail应用专用密码')
    print('3. 📋 需要帮助: 查看详细错误信息')

if __name__ == "__main__":
    main()