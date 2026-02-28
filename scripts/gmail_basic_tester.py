#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail基础功能测试脚本
用于验证Gmail配置和基础功能
"""

import smtplib
import imaplib
import email
from datetime import datetime
import getpass

class GmailTester:
    """Gmail配置测试器"""
    
    def __init__(self):
        self.email = 'qrqrrqqe@gmail.com'
        self.password = None
        
    def test_smtp_connection(self):
        """测试SMTP连接"""
        print(f'📤 测试SMTP连接 ({self.email})')
        print('-' * 40)
        
        try:
            # 获取密码
            if not self.password:
                self.password = getpass.getpass('请输入Gmail应用专用密码: ')
            
            # 创建SMTP连接
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            
            # 尝试登录
            server.login(self.email, self.password)
            
            # 连接成功
            server.quit()
            print('✅ SMTP连接成功！')
            return True
            
        except Exception as e:
            error_msg = str(e)
            if '535' in error_msg or 'BadCredentials' in error_msg:
                print('❌ SMTP连接失败: 用户名或密码错误')
                print('💡 请检查:')
                print('   • Gmail应用专用密码是否正确')
                print('   • 两步验证是否已启用')
                print('   • 应用专用密码是否已生成')
            elif '5.7.8' in error_msg:
                print('❌ SMTP连接失败: 认证问题')
                print('💡 请检查Gmail账户设置')
            else:
                print(f'❌ SMTP连接失败: {error_msg}')
            
            return False
    
    def test_imap_connection(self):
        """测试IMAP连接"""
        print(f'📥 测试IMAP连接 ({self.email})')
        print('-' * 40)
        
        try:
            # 如果没有密码，尝试获取
            if not self.password:
                self.password = getpass.getpass('请输入Gmail应用专用密码: ')
            
            # 创建IMAP连接
            mail = imaplib.IMAP4_SSL('imap.gmail.com', 993)
            mail.login(self.email, self.password)
            
            # 选择收件箱
            mail.select('inbox')
            
            # 搜索邮件
            status, messages = mail.search(None, 'ALL')
            
            if status == 'OK':
                email_count = len(messages[0].split())
                print(f'✅ IMAP连接成功！')
                print(f'📊 收件箱中有 {email_count} 封邮件')
                
                mail.close()
                mail.logout()
                return True
            else:
                print('❌ IMAP连接失败: 搜索邮件失败')
                return False
                
        except Exception as e:
            error_msg = str(e)
            if 'AUTHENTICATIONFAILED' in error_msg:
                print('❌ IMAP连接失败: 认证失败')
                print('💡 请检查Gmail应用专用密码')
            else:
                print(f'❌ IMAP连接失败: {error_msg}')
            
            return False
    
    def test_email_send(self):
        """测试邮件发送功能"""
        print(f'📧 测试邮件发送功能')
        print('-' * 40)
        
        if not self.test_smtp_connection():
            print('❌ SMTP连接失败，无法测试邮件发送')
            return False
        
        try:
            # 获取密码
            if not self.password:
                self.password = getpass.getpass('请输入Gmail应用专用密码: ')
            
            # 创建邮件内容
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            test_subject = f'🧪 Gmail功能测试邮件 ({timestamp})'
            test_body = f'''这是一封测试邮件，用于验证Gmail自动化功能。

📧 **邮件信息**
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 收件人: gc666666@sina.com
- 发件人: {self.email}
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
            
            # 发送测试邮件
            msg = f"""From: {self.email}
To: gc666666@sina.com
Subject: {test_subject}

{test_body}"""
            
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(self.email, self.password)
            server.sendmail(self.email, 'gc666666@sina.com', msg)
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
    
    def test_email_receive(self):
        """测试邮件接收功能"""
        print(f'📥 测试邮件接收功能')
        print('-' * 40)
        
        if not self.test_imap_connection():
            print('❌ IMAP连接失败，无法测试邮件接收')
            return False
        
        try:
            # 获取密码
            if not self.password:
                self.password = getpass.getpass('请输入Gmail应用专用密码: ')
            
            # 连接并检查邮件
            mail = imaplib.IMAP4_SSL('imap.gmail.com', 993)
            mail.login(self.email, self.password)
            mail.select('inbox')
            
            # 搜索最新邮件
            status, messages = mail.search(None, 'ALL')
            
            if status == 'OK':
                email_ids = messages[0].split()
                
                if email_ids:
                    # 获取最新的3封邮件
                    latest_ids = email_ids[-3:]
                    
                    print(f'✅ 邮件接收功能正常！')
                    print(f'📊 找到 {len(email_ids)} 封邮件')
                    print(f'📝 显示最新的 {len(latest_ids)} 封邮件:')
                    
                    for email_id in latest_ids:
                        status, msg_data = mail.fetch(email_id, '(RFC822)')
                        
                        if status == 'OK':
                            raw_email = msg_data[0][1]
                            email_message = email.message_from_bytes(raw_email)
                            
                            # 提取邮件信息
                            subject = email_message['Subject']
                            from_addr = email_message['From']
                            date = email_message['Date']
                            
                            print(f'📧 {subject}')
                            print(f'👤 {from_addr}')
                            print(f'📅 {date}')
                            print('-' * 30)
                
                mail.close()
                mail.logout()
                return True
            else:
                print('❌ 邮件接收失败')
                return False
                
        except Exception as e:
            print(f'❌ 邮件接收失败: {e}')
            return False
    
    def run_full_test(self):
        """运行完整测试"""
        print('🚀 开始Gmail基础功能完整测试')
        print('=' * 50)
        
        results = {}
        
        # 1. 测试SMTP连接
        print('1. 📤 测试SMTP连接...')
        results['smtp'] = self.test_smtp_connection()
        print()
        
        # 2. 测试IMAP连接
        print('2. 📥 测试IMAP连接...')
        results['imap'] = self.test_imap_connection()
        print()
        
        # 3. 测试邮件发送
        if results['smtp']:
            print('3. 📧 测试邮件发送...')
            results['send'] = self.test_email_send()
            print()
        else:
            print('❌ SMTP连接失败，跳过邮件发送测试')
            results['send'] = False
            print()
        
        # 4. 测试邮件接收
        if results['imap']:
            print('4. 📥 测试邮件接收...')
            results['receive'] = self.test_email_receive()
            print()
        else:
            print('❌ IMAP连接失败，跳过邮件接收测试')
            results['receive'] = False
            print()
        
        # 生成测试报告
        print('📊 测试结果汇总')
        print('=' * 50)
        
        passed = sum(results.values())
        total = len(results)
        
        for test_name, result in results.items():
            status = '✅ 通过' if result else '❌ 失败'
            test_display = {
                'smtp': 'SMTP连接',
                'imap': 'IMAP连接', 
                'send': '邮件发送',
                'receive': '邮件接收'
            }
            print(f'{test_display.get(test_name, test_name)}: {status}')
        
        print()
        print(f'🎯 总体结果: {passed}/{total} 项测试通过')
        
        if passed == total:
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

def main():
    """主函数"""
    print('🎯 Gmail基础功能测试器')
    print('=' * 50)
    print('这个工具将帮你验证Gmail配置是否正确')
    print('支持测试: SMTP连接、IMAP连接、邮件发送、邮件接收')
    print()
    
    # 创建测试器
    tester = GmailTester()
    
    # 询问是否运行完整测试
    choice = input('🔧 选择测试模式:\n1. 完整测试 (推荐)\n2. 单项测试\n请选择 (1/2): ')
    
    if choice == '2':
        # 单项测试
        print('\n📋 可选测试项目:')
        print('1. SMTP连接测试')
        print('2. IMAP连接测试')
        print('3. 邮件发送测试')
        print('4. 邮件接收测试')
        
        test_choice = input('请选择测试项目 (1-4): ')
        
        if test_choice == '1':
            tester.test_smtp_connection()
        elif test_choice == '2':
            tester.test_imap_connection()
        elif test_choice == '3':
            tester.test_email_send()
        elif test_choice == '4':
            tester.test_email_receive()
        else:
            print('无效选择')
    else:
        # 完整测试
        tester.run_full_test()

if __name__ == "__main__":
    main()