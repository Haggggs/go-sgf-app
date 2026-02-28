#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail邮件发送技能测试脚本
"""

import os
import sys
import time
from datetime import datetime
from gmail_sender import GmailSender

def test_basic_email():
    """测试基础邮件发送"""
    print('📧 测试基础邮件发送')
    print('-' * 40)
    
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    success = sender.send_email(
        to='gc666666@sina.com',
        subject='🧪 基础邮件测试',
        body=f'''这是基础邮件发送测试。

测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
测试内容: 基础邮件发送功能验证

✅ 功能测试项目:
• 邮件发送功能
• 中文内容支持
• UTF-8编码
• SMTP连接
• TLS加密

---
基础邮件测试邮件
'''
    )
    
    if success:
        print('✅ 基础邮件发送成功')
    else:
        print('❌ 基础邮件发送失败')
    
    return success

def test_attachment_email():
    """测试带附件邮件发送"""
    print('📎 测试带附件邮件发送')
    print('-' * 40)
    
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    # 使用已有的测试图片文件
    attachment_path = '/Users/galthran2027/Projects/tmp/gmail_test_images/test_email_v3_20260209_185927.png'
    
    if not os.path.exists(attachment_path):
        print(f'❌ 附件文件不存在: {attachment_path}')
        return False
    
    success = sender.send_email(
        to='gc666666@sina.com',
        subject='📎 带附件邮件测试',
        body=f'''这是带附件的邮件发送测试。

测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
附件文件: {os.path.basename(attachment_path)}
附件大小: {os.path.getsize(attachment_path)} bytes

✅ 功能测试项目:
• 附件添加功能
• MIME类型处理
• 文件大小支持
• 中文文件名
• 多附件支持

---
带附件测试邮件
''',
        attachments=[attachment_path]
    )
    
    if success:
        print('✅ 带附件邮件发送成功')
    else:
        print('❌ 带附件邮件发送失败')
    
    return success

def test_bulk_email():
    """测试批量邮件发送"""
    print('📦 测试批量邮件发送')
    print('-' * 40)
    
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    # 测试收件人列表
    recipients = ['gc666666@sina.com']  # 实际使用时可以添加更多收件人
    
    subject = '📦 批量邮件测试'
    body = f'''这是批量邮件发送测试。

测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
收件人数量: {len(recipients)}
测试项目: 批量邮件发送功能验证

✅ 功能测试项目:
• 批量发送功能
• 发送状态追踪
• 错误处理机制
• 性能监控
• 统计报告

---
批量测试邮件
'''
    
    results = sender.send_bulk_email(recipients, subject, body)
    
    print(f'📊 批量发送结果:')
    print(f'   总计: {results["total"]}')
    print(f'   成功: {results["success"]}')
    print(f'   失败: {results["failed"]}')
    
    if results['failed'] == 0:
        print('✅ 批量邮件发送成功')
    else:
        print(f'❌ 批量邮件发送失败 {results["failed"]} 个')
        print('失败收件人:', results['failed_recipients'])
    
    return results['failed'] == 0

def test_connection():
    """测试SMTP连接"""
    print('🔗 测试SMTP连接')
    print('-' * 40)
    
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    if sender.test_connection():
        print('✅ SMTP连接测试成功')
        return True
    else:
        print('❌ SMTP连接测试失败')
        return False

def test_template_email():
    """测试模板邮件发送"""
    print('📝 测试模板邮件发送')
    print('-' * 40)
    
    # 创建模板文件
    template_dir = os.path.join(os.path.dirname(__file__), 'templates')
    os.makedirs(template_dir, exist_ok=True)
    
    template_content = '''【{event_type}】通知

尊敬的 {name}：

您好！这是一封{event_type}通知邮件。

通知内容：
{message}

详细信息：
• 时间：{time}
• 地点：{location}
• 联系人：{contact}

注意事项：
{notes}

如有任何问题，请随时联系我们。

谢谢！

---
系统自动发送，请勿回复
'''
    
    template_path = os.path.join(template_dir, 'notification_template.txt')
    with open(template_path, 'w', encoding='utf-8') as f:
        f.write(template_content)
    
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    template_data = {
        'name': '用户',
        'event_type': '会议',
        'message': '明天下午2点有一个重要会议',
        'time': '2026-02-10 14:00',
        'location': '会议室A',
        'contact': '张经理',
        'notes': '请提前准备好相关材料'
    }
    
    success = sender.send_template_email(
        to='gc666666@sina.com',
        template_name='notification_template.txt',
        template_data=template_data
    )
    
    if success:
        print('✅ 模板邮件发送成功')
    else:
        print('❌ 模板邮件发送失败')
    
    return success

def main():
    """主函数"""
    print('🚀 Gmail邮件发送技能测试')
    print('=' * 50)
    
    # 测试连接
    print('1. 🔗 测试SMTP连接')
    connection_ok = test_connection()
    print()
    
    if not connection_ok:
        print('❌ SMTP连接失败，终止测试')
        return
    
    # 测试基础邮件
    print('2. 📧 测试基础邮件发送')
    basic_ok = test_basic_email()
    print()
    
    # 测试附件邮件
    print('3. 📎 测试带附件邮件发送')
    attachment_ok = test_attachment_email()
    print()
    
    # 测试批量邮件
    print('4. 📦 测试批量邮件发送')
    bulk_ok = test_bulk_email()
    print()
    
    # 测试模板邮件
    print('5. 📝 测试模板邮件发送')
    template_ok = test_template_email()
    print()
    
    # 汇总结果
    print('📊 测试结果汇总')
    print('=' * 50)
    
    tests = [
        ('SMTP连接', connection_ok),
        ('基础邮件', basic_ok),
        ('带附件邮件', attachment_ok),
        ('批量邮件', bulk_ok),
        ('模板邮件', template_ok)
    ]
    
    passed = 0
    for test_name, result in tests:
        status = '✅ 通过' if result else '❌ 失败'
        print(f'{test_name}: {status}')
        if result:
            passed += 1
    
    print()
    print(f'🎯 总体结果: {passed}/5 项测试通过')
    
    if passed == 5:
        print('🎉 所有测试通过！Gmail邮件发送技能完全正常')
        print('✅ 技能已准备好投入使用')
    else:
        print('⚠️ 部分测试失败，请检查配置')
    
    print()
    print('📁 技能文件位置:')
    print('   核心模块: skills/gmail-skill/gmail_sender.py')
    print('   技能文档: skills/gmail-skill/SKILL.md')
    print('   测试脚本: skills/gmail-skill/test_sender.py')

if __name__ == "__main__":
    main()