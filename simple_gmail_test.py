#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化的Gmail基础功能测试
"""

import smtplib

def test_gmail():
    """测试Gmail功能"""
    print('🎯 Gmail基础功能测试')
    print('=' * 50)
    
    email = 'qrqrrqqe@gmail.com'
    password = 'fqrg oyet rrem xjmu'
    
    print(f'📧 测试邮箱: {email}')
    print(f'🔑 测试密码: {password}')
    print()
    
    # 测试SMTP连接
    print('1. 📤 测试SMTP连接...')
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, password)
        server.quit()
        print('✅ SMTP连接成功！')
        smtp_ok = True
    except Exception as e:
        print(f'❌ SMTP连接失败: {e}')
        smtp_ok = False
    
    print()
    
    if smtp_ok:
        print('2. 📧 测试邮件发送...')
        try:
            test_message = f"""Subject: 🧪 Gmail功能测试邮件
            
这是一封测试邮件，用于验证Gmail自动化功能。

📧 **测试信息**
- 发送时间: 2026-02-09 20:17
- 收件人: gc666666@sina.com
- 发件人: {email}
- 用途: Gmail功能测试

✅ **测试结果**
- SMTP连接: ✅ 成功
- 邮件发送: 🔄 正在测试

---
测试邮件 - 请勿回复
"""
            
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(email, password)
            server.sendmail(email, 'gc666666@sina.com', test_message)
            server.quit()
            
            print('✅ 邮件发送成功！')
            print('💡 请检查邮箱是否收到测试邮件')
            send_ok = True
            
        except Exception as e:
            print(f'❌ 邮件发送失败: {e}')
            send_ok = False
    else:
        print('❌ SMTP连接失败，跳过邮件发送测试')
        send_ok = False
    
    print()
    print('📊 测试结果汇总')
    print('=' * 50)
    
    tests = [
        ('SMTP连接', smtp_ok),
        ('邮件发送', send_ok)
    ]
    
    passed = 0
    for test_name, result in tests:
        status = '✅ 通过' if result else '❌ 失败'
        print(f'{test_name}: {status}')
        if result:
            passed += 1
    
    print()
    print(f'🎯 总体结果: {passed}/2 项测试通过')
    
    if passed == 2:
        print('🎉 所有测试通过！Gmail配置成功！')
        print('✅ 可以开始使用Gmail自动化功能')
    else:
        print('⚠️ 部分测试失败，请检查配置')
    
    print()
    print('🚀 下一步:')
    if passed == 2:
        print('1. ✅ 现在可以开始使用自动化功能')
        print('2. 📋 保存配置信息')
        print('3. 🎉 开始实施第二阶段')
    else:
        print('1. ⚠️ 请检查密码是否正确')
        print('2. 🔐 可能需要重新生成应用专用密码')

if __name__ == "__main__":
    test_gmail()