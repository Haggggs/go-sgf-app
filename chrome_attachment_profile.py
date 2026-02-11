#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
专用Chrome配置文件管理器
用于附件上传测试
"""

import os
import subprocess
import json
import shutil
from datetime import datetime

def create_chrome_attachment_profile():
    """创建附件上传专用的Chrome配置"""
    profile_dir = os.path.expanduser("~/chrome_attachment_profile")
    
    # 创建目录
    os.makedirs(profile_dir, exist_ok=True)
    os.makedirs(profile_dir + "/Default", exist_ok=True)
    
    # 创建基础配置文件
    preferences = {
        "profile": {
            "name": "Attachment Upload Profile",
            "avatar_index": 0
        },
        "browser": {
            "enabled_labs_experiments": []
        },
        "download": {
            "directory_upgrade": True,
            "default_directory": os.path.expanduser("~/Downloads")
        }
    }
    
    # 保存配置
    prefs_file = profile_dir + "/Default/Preferences"
    with open(prefs_file, 'w', encoding='utf-8') as f:
        json.dump(preferences, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Chrome配置文件已创建: {prefs_file}")
    return profile_dir

def launch_with_profile():
    """启动带有专用配置文件的Chrome"""
    profile_dir = create_chrome_attachment_profile()
    
    chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not os.path.exists(chrome_path):
        print("❌ Chrome未找到")
        return False
    
    # 启动命令
    cmd = [
        chrome_path,
        f"--user-data-dir={profile_dir}",
        "--profile-directory=Default",
        "--disable-web-security",
        "--allow-file-access-from-files"
    ]
    
    print(f"🚀 启动Chrome配置文件模式...")
    subprocess.Popen(cmd)
    return True

if __name__ == "__main__":
    launch_with_profile()
