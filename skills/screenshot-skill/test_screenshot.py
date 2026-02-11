#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
截屏技能测试脚本
"""

import os
import sys
import time
from datetime import datetime
from screenshot_manager import ScreenshotManager

def test_permissions():
    """测试截屏权限"""
    print('🔒 测试截屏权限')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    
    if screenshot._check_permissions():
        print('✅ 截屏权限测试通过')
        return True
    else:
        print('❌ 截屏权限测试失败')
        print('💡 请检查:')
        print('   • 系统偏好设置 > 安全性与隐私 > 隐私')
        print('   • 屏幕录制权限')
        print('   • 辅助功能权限')
        return False

def test_full_screen():
    """测试全屏截屏"""
    print('🖼️ 测试全屏截屏')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    filename = screenshot._get_filename('test_full_screen')
    
    success = screenshot.full_screen(filename)
    
    if success and os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f'✅ 全屏截屏成功: {filename}')
        print(f'📊 文件大小: {file_size} bytes')
        
        # 显示文件信息
        info = screenshot.get_screenshot_info(filename)
        if info.get('exists'):
            print(f'📐 图片尺寸: {info.get("width")}x{info.get("height")}')
            print(f'🎨 图片格式: {info.get("format")}')
        
        # 清理测试文件
        try:
            os.remove(filename)
            print('🗑️ 已清理测试文件')
        except:
            pass
        
        return True
    else:
        print('❌ 全屏截屏失败')
        return False

def test_area_screenshot():
    """测试区域截屏"""
    print('🎯 测试区域截屏')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    filename = screenshot._get_filename('test_area_screenshot')
    
    success = screenshot.area_screenshot(filename)
    
    if success and os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f'✅ 区域截屏成功: {filename}')
        print(f'📊 文件大小: {file_size} bytes')
        
        # 显示文件信息
        info = screenshot.get_screenshot_info(filename)
        if info.get('exists'):
            print(f'📐 图片尺寸: {info.get("width")}x{info.get("height")}')
            print(f'🎨 图片格式: {info.get("format")}')
        
        # 清理测试文件
        try:
            os.remove(filename)
            print('🗑️ 已清理测试文件')
        except:
            pass
        
        return True
    else:
        print('❌ 区域截屏失败')
        return False

def test_window_screenshot():
    """测试窗口截屏"""
    print('🪟 测试窗口截屏')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    filename = screenshot._get_filename('test_window_screenshot')
    
    # 注意：窗口截屏需要用户交互，这里只测试基本功能
    success = screenshot.window_screenshot(filename, test=True)
    
    if success:
        print('✅ 窗口截屏测试通过（需要用户交互）')
        return True
    else:
        print('❌ 窗口截屏测试失败')
        return False

def test_delayed_screenshot():
    """测试延迟截屏"""
    print('⏰ 测试延迟截屏')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    filename = screenshot._get_filename('test_delayed')
    
    print(f'⏱️ 将在3秒后进行全屏截屏...')
    success = screenshot.delayed_screenshot(3, filename)
    
    if success and os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f'✅ 延迟截屏成功: {filename}')
        print(f'📊 文件大小: {file_size} bytes')
        
        # 清理测试文件
        try:
            os.remove(filename)
            print('🗑️ 已清理测试文件')
        except:
            pass
        
        return True
    else:
        print('❌ 延迟截屏失败')
        return False

def test_format_conversion():
    """测试格式转换"""
    print('🔄 测试格式转换')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    
    # 先创建一个PNG文件
    png_filename = screenshot._get_filename('test_convert', 'png')
    jpg_filename = screenshot._get_filename('test_convert', 'jpg')
    
    success = screenshot.full_screen(png_filename)
    
    if success and os.path.exists(png_filename):
        print(f'✅ 原始PNG文件已创建: {png_filename}')
        
        # 转换为JPG
        convert_success = screenshot.convert_format(png_filename, jpg_filename, 'jpg')
        
        if convert_success and os.path.exists(jpg_filename):
            png_size = os.path.getsize(png_filename)
            jpg_size = os.path.getsize(jpg_filename)
            
            print(f'✅ 格式转换成功: {jpg_filename}')
            print(f'📊 PNG大小: {png_size} bytes')
            print(f'📊 JPG大小: {jpg_size} bytes')
            
            # 清理测试文件
            try:
                os.remove(png_filename)
                os.remove(jpg_filename)
                print('🗑️ 已清理测试文件')
            except:
                pass
            
            return True
        else:
            print('❌ 格式转换失败')
            return False
    else:
        print('❌ 创建PNG文件失败')
        return False

def test_batch_screenshot():
    """测试批量截屏"""
    print('📦 测试批量截屏')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    
    # 创建输出文件列表
    output_files = []
    for i in range(3):
        filename = screenshot._get_filename(f'test_batch_{i+1}')
        output_files.append(filename)
    
    print(f'📊 将进行 {len(output_files)} 次全屏截屏...')
    
    results = screenshot.batch_screenshot(output_files, 'full_screen')
    
    print(f'📊 批量截屏结果:')
    print(f'   总计: {results["total"]}')
    print(f'   成功: {results["success"]}')
    print(f'   失败: {results["failed"]}')
    
    # 清理测试文件
    try:
        for filename in output_files:
            if os.path.exists(filename):
                os.remove(filename)
        print('🗑️ 已清理测试文件')
    except:
        pass
    
    return results['failed'] == 0

def test_cleanup():
    """测试清理功能"""
    print('🧹 测试清理功能')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    
    # 创建一些测试文件
    for i in range(3):
        filename = screenshot._get_filename(f'cleanup_test_{i}')
        screenshot.full_screen(filename)
    
    print('📊 创建了3个测试文件，现在清理1天前的文件...')
    
    results = screenshot.clean_old_screenshots(days=0)  # 清理1天前的文件
    
    print(f'📊 清理结果:')
    print(f'   总计检查: {results.get("total", 0)}')
    print(f'   删除数量: {results.get("deleted", 0)}')
    
    return results.get('deleted', 0) > 0

def test_file_info():
    """测试文件信息获取"""
    print('📋 测试文件信息获取')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    filename = screenshot._get_filename('test_info')
    
    # 创建测试文件
    success = screenshot.full_screen(filename)
    
    if success and os.path.exists(filename):
        # 获取文件信息
        info = screenshot.get_screenshot_info(filename)
        
        print('📊 文件信息:')
        for key, value in info.items():
            print(f'   {key}: {value}')
        
        # 清理测试文件
        try:
            os.remove(filename)
            print('🗑️ 已清理测试文件')
        except:
            pass
        
        return True
    else:
        print('❌ 创建测试文件失败')
        return False

def test_status():
    """测试状态获取"""
    print('📊 测试状态获取')
    print('-' * 40)
    
    screenshot = ScreenshotManager()
    status = screenshot.get_screenshot_status()
    
    print('📊 截屏管理器状态:')
    for key, value in status.items():
        print(f'   {key}: {value}')
    
    return True

def main():
    """主函数"""
    print('📸 截屏技能测试')
    print('=' * 50)
    
    # 检查权限
    print('1. 🔒 测试截屏权限...')
    permissions_ok = test_permissions()
    print()
    
    if not permissions_ok:
        print('❌ 权限测试失败，终止测试')
        return
    
    # 测试各种截屏功能
    tests = [
        ('2. 🖼️ 全屏截屏', test_full_screen),
        ('3. 🎯 区域截屏', test_area_screenshot),
        ('4. 🪟 窗口截屏', test_window_screenshot),
        ('5. ⏰ 延迟截屏', test_delayed_screenshot),
        ('6. 🔄 格式转换', test_format_conversion),
        ('7. 📦 批量截屏', test_batch_screenshot),
        ('8. 🧹 清理功能', test_cleanup),
        ('9. 📋 文件信息', test_file_info),
        ('10. 📊 状态获取', test_status)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(test_name)
        success = test_func()
        results.append(success)
        print()
    
    # 汇总结果
    print('📊 测试结果汇总')
    print('=' * 50)
    
    passed = sum(results)
    total = len(results)
    
    for i, (test_name, _) in enumerate(tests):
        status = '✅ 通过' if results[i] else '❌ 失败'
        print(f'{test_name}: {status}')
    
    print()
    print(f'🎯 总体结果: {passed}/{total} 项测试通过')
    
    if passed == total:
        print('🎉 所有测试通过！截屏技能完全正常')
        print('✅ 技能已准备好投入使用')
    else:
        print('⚠️ 部分测试失败，请检查配置')
    
    print()
    print('📁 技能文件位置:')
    print('   核心模块: skills/screenshot-skill/screenshot_manager.py')
    print('   技能文档: skills/screenshot-skill/SKILL.md')
    print('   测试脚本: skills/screenshot-skill/test_screenshot.py')

if __name__ == "__main__":
    main()