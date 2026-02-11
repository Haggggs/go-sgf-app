#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用已知密码测试Gmail基础功能
"""

import smtplib
import imaplib
import email
from datetime import datetime

def test_gmail_with_password(email, password):
    """使用给定密码测试Gmail功能"""
    print('🎯 Gmail基础功能测试 (使用已知密码)')
    print('=' * 50)
    
    results = {}
    
    # 1. 测试SMTP连接
    print('1. 📤 测试SMTP连接...')
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, password)
        server.quit()
        print('✅ SMTP连接成功！')
        results['smtp'] = True
    except Exception as e:
        print(f'❌ SMTP连接失败: {e}')
        results['smtp'] = False
    
    print()
    
    # 2. 测试IMAP连接
    print('2. 📥 测试IMAP连接...')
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
            results['imap'] = True
        else:
            print('❌ IMAP连接失败')
            results['imap'] = False
            
    except Exception as e:
        print(f'❌ IMAP连接失败: {e}')
        results['imap'] = False
    
    print()
    
    # 3. 测试邮件发送
    if results['smtp']:
        print('3. 📧 测试邮件发送...')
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
            results['send'] = True
            
        except Exception as e:
            print(f'❌ 邮件发送失败: {e}')
            results['send'] = False
    else:
        print('❌ SMTP连接失败，跳过邮件发送测试')
        results['send'] = False
    
    print()
    
    # 4. 测试邮件接收
    if results['imap']:
        print('4. 📥 测试邮件接收...')
        try:
            mail = imaplib.IMAP4_SSL('imap.gmail.com', 993)
            mail.login(email, password)
            mail.select('inbox')
            status, messages = mail.search(None, 'ALL')
            
            if status == 'OK':
                email_ids = messages[0].split()
                
                if email_ids:
                    print(f'✅ 邮件接收功能正常！')
                    print(f'📊 总邮件数量: {len(email_ids)}')
                    
                    # 获取最新的3封邮件
                    latest_ids = email_ids[-3:]
                    print(f'📝 显示最新的 {len(latest_ids)} 封邮件:')
                    
                    for i, email_id in enumerate(latest_ids, 1):
                        status, msg_data = mail.fetch(email_id, '(RFC822)')
                        
                        if status == 'OK':
                            raw_email = msg_data[0][1]
                            email_message = email.message_from_bytes(raw_email)
                            
                            # 提取邮件信息
                            subject = email_message['Subject']
                            from_addr = email_message['From']
                            date = email_message['Date']
                            
                            print(f'📧 第{i}封: {subject}')
                            print(f'👤 {from_addr}')
                            print(f'📅 {date}')
                            print('-' * 30)
                
                mail.close()
                mail.logout()
                results['receive'] = True
            else:
                print('❌ 邮件接收失败')
                results['receive'] = False
                
        except Exception as e:
            print(f'❌ 邮件接收失败: {e}')
            results['receive'] = False
    else:
        print('❌ IMAP连接失败，跳过邮件接收测试')
        results['receive'] = False
    
    print()
    
    # 生成测试报告
    print('📊 测试结果汇总')
    print('=' * 50)
    
    tests = [
        ('SMTP连接', results.get('smtp', False)),
        ('IMAP连接', results.get('imap', False)),
        ('邮件发送', results.get('send', False)),
        ('邮件接收', results.get('receive', False))
    ]
    
    passed = sum(1 for _, result in tests if result)
    total = len(tests)
    
    for test_name, result in tests:
        status = '✅ 通过' if result else '❌ 失败'
        print(f'{test_name}: {status}')
    
    print()
    print(f'🎯 总体结果: {passed}/{total} 项测试通过')
    
    if passed == total:
        print('🎉 所有测试通过！Gmail配置成功！')
        print('✅ 可以开始使用Gmail自动化功能')
        return True
    else:
        print('⚠️ 部分测试失败，请检查配置')
        print('💡 建议检查:')
        print('   • Gmail应用专用密码')
        print('   • 两步验证设置')
        print('   • 网络连接')
        return False

def main():
    """主函数"""
    # 配置信息
    email = 'qrqrrqqe@gmail.com'
    password = 'fqrg oyet rrem xjmu'  # 使用你提供的密码
    
    # 运行测试
    success = test_gmail_with_password(email, password)
    
    print()
    print('🚀 下一步建议:')
    if success:
        print('1. ✅ 所有测试通过！现在可以开始使用自动化功能')
        print('2. 📋 保存这个脚本以便以后使用')
        print('3. 🎉 开始实施第二阶段：添加定时任务和自动回复')
    else:
        print('1. ⚠️ 测试失败，请检查密码是否正确')
        print('2. 🔐 可能需要重新生成应用专用密码')
        print('3. 📋 检查Gmail两步验证设置')

if __name__ == "__main__":
    main()