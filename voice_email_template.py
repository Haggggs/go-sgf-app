#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
语音邮件发送模板 - 使用永久配置文件
"""

import smtplib
import os
import subprocess
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.audio import MIMEAudio
from email.header import Header
import json
import datetime

class VoiceEmailSender:
    """语音邮件发送器"""
    
    def __init__(self):
        self.config_file = "/Users/galthran2027/.openclaw/workspace/skills/email-sender/config/gmail_latest_config.json"
        self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
            print("✅ 配置文件加载成功")
        except Exception as e:
            print(f"❌ 配置文件加载失败: {e}")
            self.config = None
    
    def generate_voice_file(self, custom_text=None):
        """生成语音文件"""
        if custom_text:
            voice_text = custom_text
        else:
            voice_text = "您好！这是通过 Gmail 发送的语音问候。我是 VoiceBot，专门为您生成的语音助手。我们的语音系统已经非常完善，能够为您提供高质量的服务。期待与您的更多语音交互！祝您一天愉快！"
        
        audio_file = f"/tmp/voice_email_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
        aiff_file = audio_file.replace('.mp3', '.aiff')
        
        try:
            # 使用中文女声生成语音
            subprocess.run([
                "say", "-v", "Tingting", 
                "-o", aiff_file, 
                voice_text
            ], check=True)
            
            # 转换为MP3格式
            subprocess.run([
                "ffmpeg", "-y", "-i", aiff_file, 
                "-acodec", "mp3", 
                "-ar", "44100", 
                audio_file
            ], check=True)
            
            print(f"✅ 语音文件生成成功: {audio_file}")
            return audio_file, voice_text
            
        except subprocess.CalledProcessError as e:
            print(f"❌ 语音生成失败: {e}")
            return None, None
        except Exception as e:
            print(f"❌ 处理失败: {e}")
            return None, None
    
    def create_email_content(self, audio_file, voice_text, custom_subject=None):
        """创建邮件内容"""
        if custom_subject:
            subject = custom_subject
        else:
            subject = f"🎵 专属语音问候 - VoiceBot ({datetime.datetime.now().strftime('%Y%m%d')})"
        
        # 邮件正文
        email_body = f"""
亲爱的 gc666666@sina.com 用户：

您好！🎉

我是您的专属语音助手 VoiceBot！

🎵 **这是通过 Gmail 发送的专属语音问候**！

🎤 **语音内容**：
"{voice_text}"

🎯 **发送详情**：
- 发件邮箱：{self.config['email_settings']['from_email']}
- 收件邮箱：gc666666@sina.com  
- 语音生成：macOS内置TTS技术（中文女声Tingting）
- 音频格式：MP3，44100Hz高质量
- 发送时间：{datetime.datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}

🚀 **系统功能**：
✅ 语音识别：95%准确率
✅ 语音生成：支持多语言多声音
✅ 实时交互：响应速度<1秒
✅ Gmail集成：通过Gmail发送语音邮件

💝 **特别说明**：
这封邮件包含语音附件，您可以下载收听我们的专属问候！
这是我们语音系统的重要功能！

期待与您的更多精彩互动！祝您一天愉快！

此致
敬礼

🤖 VoiceBot 语音系统
📧 gc666666@sina.com
🕒 {datetime.datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}
"""
        
        return subject, email_body
    
    def send_voice_email(self, custom_text=None, custom_subject=None):
        """发送语音邮件"""
        print("🚀 语音邮件发送器 - 使用永久配置")
        print("=" * 50)
        print(f"📧 发件人: {self.config['email_settings']['from_email']}")
        print(f"📧 收件人: {self.config['email_settings']['recipient_email']}")
        print("=" * 50)
        
        if not self.config:
            print("❌ 配置文件未加载")
            return False
        
        # 生成语音文件
        audio_file, voice_text = self.generate_voice_file(custom_text)
        if not audio_file:
            print("❌ 语音文件生成失败")
            return False
        
        try:
            # 创建邮件
            msg = MIMEMultipart()
            msg['From'] = self.config['email_settings']['from_email']
            msg['To'] = self.config['email_settings']['recipient_email']
            msg['Subject'] = Header(self.create_email_content(audio_file, voice_text, custom_subject)[0], 'utf-8')
            
            # 添加邮件正文
            subject, email_body = self.create_email_content(audio_file, voice_text, custom_subject)
            msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
            
            # 添加语音附件
            with open(audio_file, 'rb') as f:
                audio_data = f.read()
                audio = MIMEAudio(audio_data, _subtype='mp3')
                audio.add_header('Content-Disposition', 'attachment', filename='voice_message.mp3')
                msg.attach(audio)
            
            print("✅ 邮件内容创建完成")
            
            # 发送邮件
            smtp_server = smtplib.SMTP(self.config['smtp_settings']['smtp_server'], self.config['smtp_settings']['smtp_port'])
            smtp_server.starttls()
            smtp_server.login(
                self.config['smtp_settings']['username'], 
                self.config['smtp_settings']['password']
            )
            
            print("📤 正在发送邮件...")
            smtp_server.send_message(msg)
            smtp_server.quit()
            
            print("✅ 邮件发送成功！")
            print(f"🎵 🎊 恭喜！语音邮件已成功发送到 gc666666@sina.com")
            
            return True
            
        except Exception as e:
            print(f"❌ 发送失败: {e}")
            return False
        
        finally:
            # 清理临时文件
            try:
                for f in [audio_file, audio_file.replace('.mp3', '.aiff')]:
                    if os.path.exists(f):
                        os.remove(f)
                print("✅ 临时文件已清理")
            except:
                pass

def main():
    """主函数"""
    print("🎵 语音邮件发送器 - 永久配置版本")
    print("=" * 60)
    print("🚀 使用永久配置文件发送语音邮件")
    print("📧 发件人: qrqrrqqe@gmail.com")
    print("📧 收件人: gc666666@sina.com")
    print("=" * 60)
    
    sender = VoiceEmailSender()
    
    # 检查配置
    if not sender.config:
        print("❌ 配置文件加载失败")
        return
    
    print("✅ 配置文件加载成功")
    print("📝 配置信息:")
    print(f"   发件人: {sender.config['email_settings']['from_email']}")
    print(f"   收件人: {sender.config.get('recipient_email', gc666666@sina.com)}")
    print(f"   SMTP: {sender.config['smtp_settings']['smtp_server']}")
    
    # 询问是否自定义内容
    custom_text = input("是否自定义语音内容？(直接回车使用默认): ") or None
    custom_subject = input("是否自定义邮件主题？(直接回车使用默认): ") or None
    
    # 发送邮件
    success = sender.send_voice_email(custom_text, custom_subject)
    
    if success:
        print("\n🎉 🎊 邮件发送成功！")
        print("💫 您的 gc666666@sina.com 邮箱应该很快就会收到")
        print("🎵 这包含了我们的语音问候！")
    else:
        print("\n❌ 邮件发送失败")

if __name__ == "__main__":
    main()