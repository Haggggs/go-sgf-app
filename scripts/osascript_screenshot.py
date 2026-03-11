#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用osascript进行截屏
macOS自带的截屏功能
"""

import subprocess
import os
from datetime import datetime

def take_screenshot():
    """使用osascript进行截屏"""
    try:
        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'feishu_screenshot_{timestamp}.png'
        save_path = f'/Users/galthran2027/.openclaw/workspace/{filename}'
        
        print(f'📸 开始截屏...')
        print(f'📁 保存路径: {save_path}')
        
        # 使用osascript调用截屏功能
        # Cmd+Shift+4 进行区域截屏
        # 这里我们使用Cmd+Shift+3 进行全屏截屏，然后移动文件
        applescript = f'''
        tell application "System Events"
            tell (path to front application as text)
                activate
            end tell
            delay 1
            key down {{command}}
            key down {{shift}}
            key down {{3}}
            delay 0.5
            key up {{3}}
            key up {{shift}}
            key up {{command}}
        end tell
        delay 2
        
        -- 查找最新的截图文件
        set screenshotsFolder to (path to home folder as text) & "Pictures:Screen Shots:"
        set newestScreenshot to ""
        set newestDate to 0
        
        tell application "Finder"
            set screenshotFiles to (files of folder screenshotsFolder)
            repeat with aFile in screenshotFiles
                if name of aFile ends with ".png" then
                    set fileDate to creation date of aFile
                    if fileDate > newestDate then
                        set newestDate to fileDate
                        set newestScreenshot to (POSIX path of (aFile as alias))
                    end if
                end if
            end repeat
        end tell
        
        if newestScreenshot ≠ "" then
            do shell script "cp '" & newestScreenshot & "' '{save_path}'"
            return save_path
        else
            return "error"
        end if
        '''
        
        # 执行Applescript
        result = subprocess.run(['osascript', '-e', applescript], capture_output=True, text=True)
        
        if result.returncode == 0:
            if os.path.exists(save_path):
                file_size = os.path.getsize(save_path)
                print(f'✅ 截屏成功!')
                print(f'📊 文件大小: {file_size} bytes')
                print(f'📁 文件路径: {save_path}')
                print(f'✅ 截屏文件已创建: {filename}')
                return save_path
            else:
                print(f'❌ 截屏文件未找到: {save_path}')
                return None
        else:
            print(f'❌ 截屏失败: {result.stderr}')
            return None
            
    except Exception as e:
        print(f'❌ 截屏异常: {str(e)}')
        return None

if __name__ == "__main__":
    result = take_screenshot()
    print(f"结果: {result}")