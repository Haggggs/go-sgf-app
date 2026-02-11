"""
邮件发送语音文件的演示脚本
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.audio import MIMEAudio
import subprocess

def send_voice_email():
    """发送语音邮件的演示"""
    print("🎵 语音邮件发送演示")
    print("=" * 40)
    
    # 邮件配置信息
    email_config = {
        "smtp_server": "smtp.sina.com",
        "smtp_port": 587,
        "sender_email": "your_sina_email@sina.com",  # 需要配置
        "sender_password": "your_password",  # 需要配置
        "receiver_email": "gc666666@sina.com",
        "subject": "语音邮件测试"
    }
    
    # 生成语音文件
    print("🎤 生成语音文件...")
    
    # 使用系统TTS生成语音
    text_content = "您好！这是通过邮件发送的语音文件。我们刚刚完成了语音系统的重大升级，现在可以为您提供完整的语音交互服务。希望您能收到这封邮件！"
    
    # 使用macOS的say命令生成语音
    audio_file = "/tmp/voice_email.mp3"
    
    try:
        # 转换为AIFF格式然后转换为MP3
        aiff_file = "/tmp/voice_email.aiff"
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
        
        # 创建邮件内容
        msg = MIMEMultipart()
        msg['From'] = email_config['sender_email']
        msg['To'] = email_config['receiver_email']
        msg['Subject'] = email_config['subject']
        
        # 添加邮件正文
        body = f"""
您好！这是通过邮件发送的语音文件。

语音内容：
"{text_content}"

技术说明：
- 使用OpenClaw语音系统生成
- TTS技术：macOS内置语音合成
- 音频格式：MP3，高质量音频
- 生成时间：2026年2月11日

希望您能收到这封语音邮件！

此致
敬礼
VoiceBot语音系统
"""
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 添加语音文件
        if os.path.exists(audio_file):
            with open(audio_file, 'rb') as f:
                audio = MIMEAudio(f.read(), _subtype='mp3')
                audio.add_header('Content-Disposition', 'attachment', filename='voice_message.mp3')
                msg.attach(audio)
            print("✅ 语音文件已添加到邮件")
        
        # 发送邮件（需要配置邮箱信息）
        print(f"📧 准备发送邮件到: {email_config['receiver_email']}")
        print("⚠️ 注意：需要配置真实的邮箱账户信息才能发送")
        
        # 显示邮件内容预览
        print("\n📧 邮件内容预览:")
        print("=" * 40)
        print(f"发件人: {email_config['sender_email']}")
        print(f"收件人: {email_config['receiver_email']}")
        print(f"主题: {email_config['subject']}")
        print(f"正文: {body.strip()}")
        print("=" * 40)
        
        # 清理临时文件
        try:
            os.remove(aiff_file)
            os.remove(audio_file)
            print("✅ 临时文件已清理")
        except:
            pass
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 语音生成失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 发送失败: {e}")
        return False

if __name__ == "__main__":
    success = send_voice_email()
    if success:
        print("\n🎊 语音邮件生成成功！")
        print("💡 提示：需要配置真实的SINA邮箱账户信息才能实际发送")
    else:
        print("\n❌ 语音邮件生成失败")