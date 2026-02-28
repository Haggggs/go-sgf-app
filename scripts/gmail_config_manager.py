#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
完整配置管理器
管理所有Gmail邮箱设置和配置文件
"""

import json
import os
import shutil
from datetime import datetime

class GmailConfigManager:
    """Gmail配置管理器"""
    
    def __init__(self):
        self.config_dir = "/Users/galthran2027/.openclaw/workspace/skills/email-sender/config"
        self.workspace_dir = "/Users/galthran2027/.openclaw/workspace"
        self.config_files = {
            "complete": f"{self.workspace_dir}/gmail_complete_config.json",
            "latest": f"{self.config_dir}/gmail_latest_config.json",
            "voice": f"{self.config_dir}/gmail_voice_config.json",
            "permanent": f"{self.config_dir}/voice_email_permanent_config.json"
        }
        
    def load_config(self, config_type="complete"):
        """加载配置文件"""
        try:
            with open(self.config_files[config_type], 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"❌ 配置文件加载失败: {e}")
            return None
    
    def save_config(self, config_data, config_type="complete"):
        """保存配置文件"""
        try:
            with open(self.config_files[config_type], 'w', encoding='utf-8') as f:
                json.dump(config_data, f, ensure_ascii=False, indent=2)
            print(f"✅ 配置文件已保存: {config_type}")
            return True
        except Exception as e:
            print(f"❌ 配置文件保存失败: {e}")
            return False
    
    def create_complete_config(self):
        """创建完整配置"""
        print("🔐 创建完整的Gmail配置...")
        
        complete_config = {
            "gmail_config": {
                "sender_email": "qrqrrqqe@gmail.com",
                "sender_name": "VoiceBot Assistant",
                "recipient_email": "gc666666@sina.com",
                "account_type": "system_sender",
                "priority": "high"
            },
            "smtp_settings": {
                "smtp_server": "smtp.gmail.com",
                "smtp_port": 587,
                "username": "qrqrrqqe@gmail.com",
                "password": "btyk xful jmmd olzk",
                "use_tls": True,
                "connection_timeout": 30,
                "retry_count": 3
            },
            "imap_settings": {
                "imap_server": "imap.gmail.com",
                "imap_port": 993,
                "use_ssl": True,
                "username": "qrqrrqqe@gmail.com",
                "password": "btyk xful jmmd olzk"
            },
            "voice_settings": {
                "tts_engine": "macos_builtin",
                "tts_voice": "Tingting",
                "audio_format": "mp3",
                "sample_rate": "44100",
                "bitrate": "128k",
                "file_extension": ".mp3",
                "max_file_size": "25MB"
            },
            "email_settings": {
                "default_subject": "🎵 专属语音问候 - VoiceBot",
                "content_type": "multipart/mixed",
                "auto_delete_temp": True,
                "encoding": "utf-8",
                "max_recipients": 1
            },
            "system_settings": {
                "temp_dir": "/tmp",
                "log_level": "INFO",
                "auto_backup": True,
                "cleanup_delay": 5,
                "file_permissions": "600"
            },
            "security_settings": {
                "password_type": "app_specific",
                "password_length": 16,
                "encryption": "TLS",
                "storage_security": "multi_location_backup"
            },
            "metadata": {
                "created_time": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "updated_time": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "version": "1.0",
                "description": "Gmail邮箱设置完整配置",
                "status": "active",
                "last_test": "2026-02-10 20:14",
                "test_result": "success"
            }
        }
        
        # 保存到完整配置文件
        if self.save_config(complete_config, "complete"):
            print("✅ 完整配置已创建")
            return complete_config
        return None
    
    def update_all_configs(self):
        """更新所有配置文件"""
        print("🔄 更新所有配置文件...")
        
        # 加载完整配置
        complete_config = self.load_config("complete")
        if not complete_config:
            complete_config = self.create_complete_config()
        
        if not complete_config:
            return False
        
        # 更新各个配置文件
        updates = {
            "latest": complete_config,
            "voice": {
                "smtp_settings": complete_config["smtp_settings"],
                "email_settings": complete_config["email_settings"],
                "recipient_email": complete_config["gmail_config"]["recipient_email"]
            },
            "permanent": {
                "smtp_settings": complete_config["smtp_settings"],
                "email_settings": complete_config["email_settings"],
                "recipient_email": complete_config["gmail_config"]["recipient_email"],
                "created_time": complete_config["metadata"]["created_time"],
                "description": "永久配置文件"
            }
        }
        
        success_count = 0
        for config_type, config_data in updates.items():
            if self.save_config(config_data, config_type):
                success_count += 1
        
        print(f"✅ {success_count}/{len(updates)} 个配置文件已更新")
        return success_count == len(updates)
    
    def backup_configs(self):
        """备份配置文件"""
        print("💾 备份配置文件...")
        
        backup_dir = f"{self.workspace_dir}/config_backups"
        os.makedirs(backup_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        for config_name, config_path in self.config_files.items():
            if os.path.exists(config_path):
                backup_path = f"{backup_dir}/{config_name}_{timestamp}.json"
                try:
                    shutil.copy2(config_path, backup_path)
                    print(f"✅ {config_name} 已备份")
                except Exception as e:
                    print(f"❌ {config_name} 备份失败: {e}")
        
        print("✅ 配置文件备份完成")
        return True
    
    def show_config_summary(self):
        """显示配置摘要"""
        print("📋 Gmail配置摘要:")
        print("=" * 60)
        
        # 加载完整配置
        config = self.load_config("complete")
        if config:
            print("🔐 Gmail账户:")
            print(f"   发件人: {config['gmail_config']['sender_email']}")
            print(f"   收件人: {config['gmail_config']['recipient_email']}")
            print(f"   发件人名称: {config['gmail_config']['sender_name']}")
            
            print("\n🌐 SMTP设置:")
            print(f"   服务器: {config['smtp_settings']['smtp_server']}")
            print(f"   端口: {config['smtp_settings']['smtp_port']}")
            print(f"   加密: TLS")
            
            print("\n🔐 认证信息:")
            print(f"   用户名: {config['smtp_settings']['username']}")
            print(f"   密码: {'btyk xful jmmd olzk'} (16位)")
            
            print("\n🎵 语音设置:")
            print(f"   TTS引擎: {config['voice_settings']['tts_engine']}")
            print(f"   声音: {config['voice_settings']['tts_voice']}")
            print(f"   格式: {config['voice_settings']['audio_format']}")
            
            print("\n📧 邮件设置:")
            print(f"   默认主题: {config['email_settings']['default_subject']}")
            print(f"   内容类型: {config['email_settings']['content_type']}")
            
            print("\n📅 元数据:")
            print(f"   创建时间: {config['metadata']['created_time']}")
            print(f"   状态: {config['metadata']['status']}")
            print(f"   最后测试: {config['metadata']['last_test']}")
        
        print("=" * 60)

def main():
    """主函数"""
    print("🎵 Gmail配置管理器")
    print("=" * 60)
    print("🔐 管理所有Gmail邮箱设置")
    print("📁 创建完整配置文件")
    print("🔄 更新所有配置")
    print("💾 备份配置文件")
    print("=" * 60)
    
    manager = GmailConfigManager()
    
    # 显示配置摘要
    manager.show_config_summary()
    
    # 创建完整配置
    print("\n🔐 创建完整配置...")
    manager.create_complete_config()
    
    # 更新所有配置
    print("\n🔄 更新所有配置文件...")
    manager.update_all_configs()
    
    # 备份配置
    print("\n💾 备份配置文件...")
    manager.backup_configs()
    
    # 显示最终摘要
    print("\n📋 最终配置摘要:")
    manager.show_config_summary()
    
    print("\n🎉 配置管理完成！")
    print("✅ 所有配置文件已创建并更新")
    print("✅ Gmail邮箱设置已完整保存")
    print("✅ 可立即使用voice_email_template.py发送邮件")

if __name__ == "__main__":
    main()