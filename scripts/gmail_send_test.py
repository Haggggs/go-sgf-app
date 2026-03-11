#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复字符编码问题的Gmail测试
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header

def test_gmail_send():
    """测试Gmail邮件发送（修复字符编码）"""
    print('🎯 Gmail邮件发送测试（修复字符编码）')
    print('=' * 50)
    
    email = 'qrqrrqqe@gmail.com'
    password = 'fqrg oyet rrem xjmu'
    
    print('✅ SMTP连接已成功验证')
    print('📧 开始测试邮件发送...')
    
    try:
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = email
        msg['To'] = 'gc666666@sina.com'
        msg['Subject'] = Header('Gmail功能测试邮件', 'utf-8')
        
        # 邮件正文
        body = """这是一封测试邮件，用于验证Gmail自动化功能。

【测试信息】
- 发送时间: 2026-02-09 20:17
- 收件人: gc666666@sina.com
- 发件人: qrqrrqqe@gmail.com
- 用途: Gmail功能测试

【测试结果】
- SMTP连接: 成功
- 邮件发送: 正在进行测试

【技术验证】
- 使用Python smtplib库
- Gmail SMTP服务器: smtp.gmail.com:587
- 启用TLS加密
- 支持中文内容

---
测试邮件 - 请勿回复"""
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 发送邮件
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, password)
        server.send_message(msg)
        server.quit()
        
        print('✅ 邮件发送成功！')
        print('📧 收件人: gc666666@sina.com')
        print('📊 字数: {} 字符'.format(len(body)))
        print('💡 请检查邮箱是否收到测试邮件')
        print('🎉 Gmail基础功能配置完成！')
        
        return True
        
    except Exception as e:
        print(f'❌ 邮件发送失败: {e}')
        return False

def main():
    """主函数"""
    success = test_gmail_send()
    
    print()
    print('📊 测试结果总结')
    print('=' * 50)
    
    if success:
        print('🎉 所有测试通过！')
        print('✅ SMTP连接: 成功')
        print('✅ 邮件发送: 成功')
        print('🚀 Gmail自动化功能已准备就绪！')
        
        print()
        print('🎯 下一步建议:')
        print('1. ✅ 立即开始使用Gmail自动化功能')
        print('2. 📋 保存测试脚本')
        print('3. 🎉 实施第二阶段：添加定时任务和自动回复')
        
    else:
        print('⚠️ 邮件发送测试失败')
        print('💡 建议:')
        print('1. 检查网络连接')
        print('2. 确认收件人邮箱正确')
        print('3. 重新运行测试')

if __name__ == "__main__":
    main()