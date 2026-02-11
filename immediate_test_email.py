#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
立即发送测试邮件给用户
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
from datetime import datetime

def send_test_email():
    """立即发送测试邮件"""
    print('🚀 立即发送测试邮件')
    print('=' * 50)
    
    # 配置信息
    email = 'qrqrrqqe@gmail.com'
    password = 'fqrg oyet rrem xjmu'
    recipient = 'gc666666@sina.com'  # 用户邮箱
    
    print(f'📧 发件人: {email}')
    print(f'👥 收件人: {recipient}')
    print(f'🔑 密码: {password}')
    print()
    
    try:
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = email
        msg['To'] = recipient
        msg['Subject'] = Header('🧪 Gmail自动化测试邮件', 'utf-8')
        
        # 邮件正文
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        body = f"""您好！

这是一封来自Gmail自动化系统的测试邮件。

【邮件信息】
- 发送时间: {timestamp}
- 发件人: {email}
- 收件人: {recipient}
- 邮件类型: 自动化测试邮件

【测试内容】
✅ Gmail应用专用密码: 配置成功
✅ SMTP连接: 测试通过
✅ 邮件发送功能: 正常工作
✅ 自动化系统: 准备就绪

【系统状态】
🎯 Gmail自动化控制器: 运行中
📊 测试项目: 基础功能验证
🔧 技术栈: Python + smtplib
⚡ 状态: 已完成第一阶段配置

【下一步计划】
1. 完善IMAP邮件接收功能
2. 添加自动回复机制
3. 实现定时任务调度
4. 优化错误处理和日志记录

---
这是系统自动发送的测试邮件，请勿回复。

如有任何问题，请随时联系。

祝好！
Gmail自动化系统
"""
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 发送邮件
        print('📤 正在发送邮件...')
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, password)
        server.send_message(msg)
        server.quit()
        
        print()
        print('✅ 邮件发送成功！')
        print(f'📧 主题: 🧪 Gmail自动化测试邮件')
        print(f'👥 收件人: {recipient}')
        print(f'📊 字数: {len(body)} 字符')
        print(f'🕐 发送时间: {timestamp}')
        print()
        print('🎉 Gmail自动化测试邮件已成功发送！')
        print('💡 请检查邮箱是否收到测试邮件')
        print('📋 邮件内容包括:')
        print('   • 系统配置状态')
        print('   • 测试结果汇总')
        print('   • 下一步计划')
        print('   • 联系信息')
        
        return True
        
    except Exception as e:
        print(f'❌ 邮件发送失败: {e}')
        print('💡 可能的原因:')
        print('   • 网络连接问题')
        print('   • 邮箱服务问题')
        print('   • 认证信息问题')
        return False

if __name__ == "__main__":
    success = send_test_email()
    
    print()
    print('📊 发送结果总结')
    print('=' * 50)
    
    if success:
        print('🎉 发送成功!')
        print('✅ Gmail自动化系统基础功能正常')
        print('✅ 邮件发送功能验证通过')
        print('🚀 第一阶段配置完成，可以开始使用')
    else:
        print('⚠️ 发送失败')
        print('💡 建议:')
        print('1. 检查网络连接')
        print('2. 确认邮箱地址正确')
        print('3. 重新尝试发送')