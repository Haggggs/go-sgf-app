#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
浏览器自动化技能测试脚本
"""

import asyncio
import sys
import os

# 添加技能路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from browser_automation import BrowserAutomation

async def test_browser_automation():
    """测试浏览器自动化功能"""
    print("🌐 浏览器自动化技能测试")
    print("=" * 50)
    
    # 创建自动化器
    browser = BrowserAutomation(headless=True, browser_type="chromium")
    
    try:
        # 1. 测试浏览器启动
        print("1. 🔧 测试浏览器启动...")
        success = await browser.start()
        if success:
            print("✅ 浏览器启动成功")
        else:
            print("❌ 浏览器启动失败")
            return False
        
        # 2. 测试导航功能
        print("2. 📖 测试导航功能...")
        success = await browser.navigate("https://httpbin.org/get")
        if success:
            print("✅ 导航成功")
        else:
            print("❌ 导航失败")
        
        # 3. 测试获取页面信息
        print("3. 📊 测试获取页面信息...")
        title = await browser.get_page_title()
        url = await browser.get_page_url()
        print(f"   标题: {title}")
        print(f"   URL: {url}")
        
        # 4. 测试等待功能
        print("4. ⏱️ 测试等待功能...")
        success = await browser.wait_for_text("httpbin")
        if success:
            print("✅ 等待文本成功")
        else:
            print("❌ 等待文本失败")
        
        # 5. 测试数据提取
        print("5. 📋 测试数据提取...")
        data = await browser.extract_data({
            "title": "h1",
            "status_code": "pre code"
        })
        print(f"   提取的数据: {data}")
        
        # 6. 测试截图功能
        print("6. 📸 测试截图功能...")
        success = await browser.screenshot("test_screenshot.png")
        if success:
            print("✅ 截图成功")
        else:
            print("❌ 截图失败")
        
        # 7. 测试表单填写
        print("7. 📝 测试表单填写...")
        # 导航到表单页面
        await browser.navigate("https://httpbin.org/forms/post")
        await asyncio.sleep(2)
        
        form_data = {
            "input[name='custname']": "测试用户",
            "input[name='custtel']": "13800138000",
            "input[name='custemail']": "test@example.com"
        }
        
        success = await browser.fill_form(form_data)
        if success:
            print("✅ 表单填写成功")
        else:
            print("❌ 表单填写失败")
        
        # 8. 测试系统状态
        print("8. 📊 测试系统状态...")
        status = await browser.get_system_status()
        print(f"   系统状态: {status}")
        
        print("\n🎉 所有测试完成！")
        return True
        
    except Exception as e:
        print(f"❌ 测试过程中出错: {str(e)}")
        return False
    
    finally:
        # 清理资源
        print("🔄 清理资源...")
        await browser.close()

async def main():
    """主函数"""
    success = await test_browser_automation()
    
    if success:
        print("\n✅ 浏览器自动化技能测试通过！")
    else:
        print("\n❌ 浏览器自动化技能测试失败！")
        print("💡 安装说明:")
        print("1. 安装playwright: pip install playwright")
        print("2. 安装浏览器: playwright install chromium")
        print("3. 重新运行测试")

if __name__ == "__main__":
    asyncio.run(main())