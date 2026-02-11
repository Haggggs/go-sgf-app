#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chrome安全模式启动脚本
用于绕过文件上传安全限制
"""

import os
import subprocess
import time
import sys

def launch_chrome_unsafe():
    """启动带有安全限制放宽的Chrome"""
    chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    
    if not os.path.exists(chrome_path):
        print("❌ Chrome未找到，请安装Chrome浏览器")
        return False
    
    # 安全放宽参数
    chrome_args = [
        chrome_path,
        "--allow-file-access-from-files",
        "--allow-universal-access-from-files",
        "--disable-web-security",
        "--allow-access-from-files",
        "--disable-features=VizDisplayCompositor",
        "--user-data-dir=" + os.path.expanduser("~/chrome_unsafe_data")
    ]
    
    print(f"🚀 启动Chrome安全模式...")
    print(f"📝 命令: {' '.join(chrome_args)}")
    
    try:
        process = subprocess.Popen(chrome_args)
        time.sleep(3)  # 等待浏览器启动
        print("✅ Chrome已启动，安全限制已放宽")
        return True
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        return False

if __name__ == "__main__":
    launch_chrome_unsafe()
