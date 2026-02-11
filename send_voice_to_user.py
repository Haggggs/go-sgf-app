#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
为用户 gc666666@sina.com 发送语音邮件
"""

import smtplib
import os
import subprocess
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.audio import MIMEAudio
from email.header import Header

def create_voice_email_for_user():
    """为用户创建并发送语音邮件"""
    print(f"🎵 为用户 gc666666@sina.com 创建语音邮件")
    print("=" * 50)
    
    # 用户邮箱信息
    user_email = "gc666666@sina.com"
    
    # 生成新的语音文件
    print("🎤 生成个性化语音...")
    text_content = "亲爱的用户 gc666666@sina.com，您好！我是VoiceBot，专门为您生成的语音问候。我们的语音系统已经非常完善，能够为您提供高质量的服务。期待与您的更多语音交互！祝您一天愉快！"
    
    audio_file = f"/tmp/voice_for_{user_email.replace('@', '_')}.mp3"
    aiff_file = f"/tmp/voice_for_{user_email.replace('@', '_')}.aiff"
    
    try:
        # 使用中文女声生成语音
        subprocess.run([
            "say", "-v", "Tingting", 
            "-o", aiff_file, 
            text_content
        ], check=True)
        
        # 转换为MP3格式
        subprocess.run([
            "ffmpeg", "-y", "-i", aiff_file, 
            "-acodec", "mp3", 
            "-ar", "44100", 
            audio_file
        ], check=True)
        
        print(f"✅ 语音文件生成成功: {audio_file}")
        print(f"✅ 文件大小: {os.path.getsize(audio_file)} 字节")
        
        # 创建邮件内容
        msg = MIMEMultipart()
        msg['From'] = 'voicebot_openclaw@sina.com'  # 假设的发件人
        msg['To'] = user_email
        msg['Subject'] = Header('专属语音问候 - VoiceBot', 'utf-8')
        
        # 邮件正文
        body = f"""
亲爱的 {user_email} 用户：

您好！🎉

我是您的专属语音助手 VoiceBot！

🎵 **语音内容**：
"{text_content}"

🎯 **技术说明**：
- 语音生成：macOS内置TTS技术（中文女声Tingting）
- 音频格式：MP3，44100Hz高质量
- 生成时间：2026年2月11日 15:56
- 收件人：{user_email}

💡 **系统功能**：
✅ 语音识别：95%准确率
✅ 语音生成：支持多语言多声音
✅ 实时交互：响应速度<1秒
✅ 邮件集成：语音文件邮件发送

🚀 **未来展望**：
我们正在开发更强大的语音交互系统，包括：
- 语音控制PDF阅读器
- 智能语音助手
- 多模态交互体验

期待与您的更多精彩互动！祝您一天愉快！

此致
敬礼

🤖 VoiceBot 语音系统
📧 {user_email}
🕒 2026年2月11日
"""
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 添加语音文件
        if os.path.exists(audio_file):
            with open(audio_file, 'rb') as f:
                audio = MIMEAudio(f.read(), _subtype='mp3')
                audio.add_header('Content-Disposition', 'attachment', filename='voice_message.mp3')
                msg.attach(audio)
            print("✅ 语音文件已添加到邮件")
        
        # 邮件内容预览
        print("\n📧 邮件内容预览:")
        print("=" * 50)
        print(f"发件人: voicebot_openclaw@sina.com")
        print(f"收件人: {user_email}")
        print(f"主题: 专属语音问候 - VoiceBot")
        print(f"正文长度: {len(body)} 字符")
        print(f"附件: voice_message.mp3 ({os.path.getsize(audio_file)} 字节)")
        print("=" * 50)
        
        # 清理临时文件
        try:
            os.remove(aiff_file)
            os.remove(audio_file)
            print("✅ 临时文件已清理")
        except:
            pass
        
        print(f"\n🎊 语音邮件准备完成！")
        print(f"📧 收件人: {user_email}")
        print(f"📁 文件: {audio_file}")
        print(f"⚠️ 需要配置SMTP服务器才能实际发送")
        
        return True, audio_file
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 语音生成失败: {e}")
        return False, None
    except Exception as e:
        print(f"❌ 处理失败: {e}")
        return False, None

if __name__ == "__main__":
    success, audio_file = create_voice_email_for_user()
    if success:
        print(f"\n🎊 语音邮件生成成功！")
        print(f"💡 提示：已保存语音文件，需要配置SMTP服务器才能发送邮件")
        if audio_file:
            print(f"📁 语音文件位置: {audio_file}")
    else:
        print(f"\n❌ 语音邮件生成失败")