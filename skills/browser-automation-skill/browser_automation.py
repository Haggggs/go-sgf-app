#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
浏览器自动化技能核心管理器
支持网页自动化操作、数据抓取、表单填写等功能
"""

import asyncio
import json
import logging
import os
from datetime import datetime
from typing import Dict, List, Optional, Any, Union
import uuid
from pathlib import Path

try:
    from playwright.async_api import async_playwright, Browser, Page, BrowserType, ElementHandle
    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False

class BrowserAutomation:
    """浏览器自动化管理器"""
    
    def __init__(self, headless: bool = True, browser_type: str = "chromium"):
        """
        初始化浏览器自动化管理器
        
        Args:
            headless: 是否无头模式运行
            browser_type: 浏览器类型 (chromium, firefox, webkit)
        """
        self.headless = headless
        self.browser_type = browser_type
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self.logger = self._setup_logger()
        
        # 检查playwright可用性
        if not PLAYWRIGHT_AVAILABLE:
            self.logger.error("Playwright未安装，请运行: pip install playwright")
            self.logger.error("然后安装浏览器: playwright install chromium")
        
        # 配置目录
        self.config_dir = os.path.join(os.path.dirname(__file__), 'config')
        self.screenshots_dir = os.path.join(os.path.dirname(__file__), 'screenshots')
        
        # 创建目录
        os.makedirs(self.config_dir, exist_ok=True)
        os.makedirs(self.screenshots_dir, exist_ok=True)
        
    def _setup_logger(self):
        """设置日志记录"""
        logger = logging.getLogger('BrowserAutomation')
        logger.setLevel(logging.INFO)
        
        # 创建控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # 创建格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        
        # 添加处理器
        logger.addHandler(console_handler)
        
        return logger
    
    async def start(self):
        """启动浏览器"""
        if not PLAYWRIGHT_AVAILABLE:
            raise Exception("Playwright未安装")
        
        try:
            self.playwright = await async_playwright().start()
            
            # 启动浏览器
            if self.browser_type == "chromium":
                self.browser = await self.playwright.chromium.launch(
                    headless=self.headless,
                    args=[
                        '--no-sandbox',
                        '--disable-setuid-sandbox',
                        '--disable-dev-shm-usage',
                        '--disable-accelerated-2d-canvas',
                        '--no-first-run',
                        '--no-zygote',
                        '--disable-gpu'
                    ]
                )
            elif self.browser_type == "firefox":
                self.browser = await self.playwright.firefox.launch(headless=self.headless)
            elif self.browser_type == "webkit":
                self.browser = await self.playwright.webkit.launch(headless=self.headless)
            
            # 创建浏览器上下文
            self.context = await self.browser.new_context(
                viewport={"width": 1920, "height": 1080},
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            )
            
            # 创建页面
            self.page = await self.context.new_page()
            
            # 设置页面超时
            self.page.set_default_timeout(30000)  # 30秒超时
            
            self.logger.info(f"浏览器启动成功: {self.browser_type}")
            return True
            
        except Exception as e:
            self.logger.error(f"浏览器启动失败: {str(e)}")
            return False
    
    async def close(self):
        """关闭浏览器"""
        try:
            if self.page:
                await self.page.close()
            if self.context:
                await self.context.close()
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.stop()
            
            self.logger.info("浏览器已关闭")
            return True
            
        except Exception as e:
            self.logger.error(f"关闭浏览器失败: {str(e)}")
            return False
    
    async def navigate(self, url: str, timeout: int = 30000) -> bool:
        """
        导航到指定页面
        
        Args:
            url: 目标URL
            timeout: 超时时间（毫秒）
            
        Returns:
            bool: 导航成功返回True，否则返回False
        """
        try:
            if not self.page:
                await self.start()
            
            self.logger.info(f"导航到: {url}")
            
            response = await self.page.goto(url, timeout=timeout, wait_until="networkidle")
            
            if response:
                status_code = response.status
                self.logger.info(f"页面加载完成，状态码: {status_code}")
                
                if status_code == 200:
                    return True
                else:
                    self.logger.warning(f"页面加载状态码: {status_code}")
                    return False
            else:
                self.logger.error("页面加载失败")
                return False
                
        except Exception as e:
            self.logger.error(f"导航失败: {str(e)}")
            return False
    
    async def click(self, selector: str, timeout: int = 10000) -> bool:
        """
        点击元素
        
        Args:
            selector: 元素选择器
            timeout: 超时时间（毫秒）
            
        Returns:
            bool: 点击成功返回True，否则返回False
        """
        try:
            element = await self.wait_for_element(selector, timeout)
            if element:
                await element.click()
                self.logger.info(f"点击成功: {selector}")
                return True
            else:
                self.logger.error(f"元素未找到，无法点击: {selector}")
                return False
                
        except Exception as e:
            self.logger.error(f"点击失败: {selector} - {str(e)}")
            return False
    
    async def fill(self, selector: str, text: str, timeout: int = 10000) -> bool:
        """
        填充文本到输入框
        
        Args:
            selector: 元素选择器
            text: 要填入的文本
            timeout: 超时时间（毫秒）
            
        Returns:
            bool: 填充成功返回True，否则返回False
        """
        try:
            element = await self.wait_for_element(selector, timeout)
            if element:
                await element.fill(text)
                self.logger.info(f"填充成功: {selector} = {text}")
                return True
            else:
                self.logger.error(f"元素未找到，无法填充: {selector}")
                return False
                
        except Exception as e:
            self.logger.error(f"填充失败: {selector} - {str(e)}")
            return False
    
    async def fill_form(self, form_data: Dict[str, Any], timeout: int = 10000) -> bool:
        """
        填充表单
        
        Args:
            form_data: 表单数据字典
            timeout: 超时时间（毫秒）
            
        Returns:
            bool: 填充成功返回True，否则返回False
        """
        try:
            success_count = 0
            total_count = len(form_data)
            
            for selector, value in form_data.items():
                if value is None:
                    continue
                    
                if isinstance(value, str):
                    # 文本输入
                    if await self.fill(selector, value, timeout):
                        success_count += 1
                elif isinstance(value, bool):
                    # 复选框
                    if value:
                        if await self.click(selector, timeout):
                            success_count += 1
                    else:
                        # 取消勾选
                        element = await self.wait_for_element(selector, timeout)
                        if element and await element.is_checked():
                            await element.click()
                            success_count += 1
                elif isinstance(value, list):
                    # 多选框或下拉框
                    for option in value:
                        if await self.click(f"{selector} option[value='{option}']", timeout):
                            success_count += 1
                        elif await self.click(f"{selector} option:contains('{option}')", timeout):
                            success_count += 1
            
            self.logger.info(f"表单填充完成: {success_count}/{total_count}")
            return success_count == total_count
            
        except Exception as e:
            self.logger.error(f"表单填充失败: {str(e)}")
            return False
    
    async def wait_for_element(self, selector: str, timeout: int = 10000) -> Optional[ElementHandle]:
        """
        等待元素出现
        
        Args:
            selector: 元素选择器
            timeout: 超时时间（毫秒）
            
        Returns:
            ElementHandle: 找到的元素，超时返回None
        """
        try:
            element = await self.page.wait_for_selector(selector, timeout=timeout)
            return element
        except Exception:
            return None
    
    async def extract_data(self, selectors: Dict[str, str]) -> Dict[str, Any]:
        """
        提取数据
        
        Args:
            selectors: 选择器字典 {key: selector}
            
        Returns:
            Dict: 提取的数据
        """
        try:
            data = {}
            
            for key, selector in selectors.items():
                try:
                    element = await self.page.query_selector(selector)
                    if element:
                        # 根据选择器类型提取不同数据
                        if selector.startswith('text='):
                            # 纯文本
                            text = await element.inner_text()
                            data[key] = text.strip()
                        elif selector.startswith('href='):
                            # 链接
                            href = await element.get_attribute('href')
                            data[key] = href
                        else:
                            # 默认文本内容
                            text = await element.inner_text()
                            data[key] = text.strip()
                    else:
                        data[key] = None
                        
                except Exception as e:
                    self.logger.warning(f"提取数据失败 {key}: {str(e)}")
                    data[key] = None
            
            self.logger.info(f"数据提取完成: {len(data)} 项")
            return data
            
        except Exception as e:
            self.logger.error(f"数据提取失败: {str(e)}")
            return {}
    
    async def screenshot(self, filename: str = None, full_page: bool = True) -> bool:
        """
        截图
        
        Args:
            filename: 截图文件名，默认使用时间戳
            full_page: 是否全页截图
            
        Returns:
            bool: 截图成功返回True，否则返回False
        """
        try:
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"screenshot_{timestamp}.png"
            
            if not filename.endswith('.png'):
                filename += '.png'
            
            filepath = os.path.join(self.screenshots_dir, filename)
            
            await self.page.screenshot(
                path=filepath,
                full_page=full_page,
                type="png"
            )
            
            file_size = os.path.getsize(filepath)
            self.logger.info(f"截图成功: {filepath} ({file_size} bytes)")
            return True
            
        except Exception as e:
            self.logger.error(f"截图失败: {str(e)}")
            return False
    
    async def execute_script(self, script: str) -> Any:
        """
        执行JavaScript脚本
        
        Args:
            script: JavaScript脚本
            
        Returns:
            Any: 脚本执行结果
        """
        try:
            result = await self.page.evaluate(script)
            self.logger.info(f"脚本执行成功")
            return result
            
        except Exception as e:
            self.logger.error(f"脚本执行失败: {str(e)}")
            return None
    
    async def scroll_to_bottom(self) -> bool:
        """
        滚动到页面底部
        
        Returns:
            bool: 滚动成功返回True，否则返回False
        """
        try:
            await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            self.logger.info("滚动到底部")
            return True
            
        except Exception as e:
            self.logger.error(f"滚动失败: {str(e)}")
            return False
    
    async def scroll_to_element(self, selector: str) -> bool:
        """
        滚动到指定元素
        
        Args:
            selector: 元素选择器
            
        Returns:
            bool: 滚动成功返回True，否则返回False
        """
        try:
            element = await self.wait_for_element(selector)
            if element:
                await element.scroll_into_view_if_needed()
                self.logger.info(f"滚动到元素: {selector}")
                return True
            else:
                self.logger.error(f"元素未找到，无法滚动: {selector}")
                return False
                
        except Exception as e:
            self.logger.error(f"滚动失败: {str(e)}")
            return False
    
    async def get_page_title(self) -> str:
        """
        获取页面标题
        
        Returns:
            str: 页面标题
        """
        try:
            title = await self.page.title()
            return title
            
        except Exception as e:
            self.logger.error(f"获取标题失败: {str(e)}")
            return ""
    
    async def get_page_url(self) -> str:
        """
        获取页面URL
        
        Returns:
            str: 页面URL
        """
        try:
            url = self.page.url
            return url
            
        except Exception as e:
            self.logger.error(f"获取URL失败: {str(e)}")
            return ""
    
    async def get_element_count(self, selector: str) -> int:
        """
        获取元素数量
        
        Args:
            selector: 元素选择器
            
        Returns:
            int: 元素数量
        """
        try:
            elements = await self.page.query_selector_all(selector)
            return len(elements)
            
        except Exception as e:
            self.logger.error(f"获取元素数量失败: {str(e)}")
            return 0
    
    async def wait_for_text(self, text: str, timeout: int = 30000) -> bool:
        """
        等待页面包含指定文本
        
        Args:
            text: 要等待的文本
            timeout: 超时时间（毫秒）
            
        Returns:
            bool: 找到文本返回True，否则返回False
        """
        try:
            await self.page.wait_for_function(
                f"document.body.innerText.includes('{text}')",
                timeout=timeout
            )
            self.logger.info(f"等待文本成功: {text}")
            return True
            
        except Exception:
            self.logger.warning(f"等待文本超时: {text}")
            return False
    
    async def batch_click(self, selectors: List[str], timeout: int = 10000) -> Dict[str, bool]:
        """
        批量点击元素
        
        Args:
            selectors: 选择器列表
            timeout: 超时时间（毫秒）
            
        Returns:
            Dict: 点击结果 {selector: success}
        """
        results = {}
        
        for selector in selectors:
            success = await self.click(selector, timeout)
            results[selector] = success
        
        self.logger.info(f"批量点击完成: {sum(results.values())}/{len(results)} 成功")
        return results
    
    async def get_system_status(self) -> Dict:
        """
        获取系统状态
        
        Returns:
            Dict: 系统状态信息
        """
        return {
            "playwright_available": PLAYWRIGHT_AVAILABLE,
            "browser_started": self.browser is not None,
            "context_created": self.context is not None,
            "page_loaded": self.page is not None,
            "current_url": await self.get_page_url(),
            "page_title": await self.get_page_title(),
            "browser_type": self.browser_type,
            "headless_mode": self.headless,
            "screenshots_dir": self.screenshots_dir
        }


# 使用示例和测试
async def main():
    """主函数 - 演示使用方法"""
    print("🌐 浏览器自动化演示")
    print("=" * 50)
    
    # 创建自动化器
    browser = BrowserAutomation(headless=True, browser_type="chromium")
    
    try:
        # 启动浏览器
        print("🚀 启动浏览器...")
        success = await browser.start()
        
        if not success:
            print("❌ 浏览器启动失败")
            return
        
        # 导航到示例页面
        print("📖 导航到示例页面...")
        await browser.navigate("https://httpbin.org/forms/post")
        
        # 等待页面加载
        await asyncio.sleep(2)
        
        # 填充表单
        print("📝 填充表单...")
        form_data = {
            "input[name='custname']": "张三",
            "input[name='custtel']": "13800138000",
            "input[name='custemail']": "zhangsan@example.com",
            "input[name='size']": "large",
            "input[name='topping']": "bacon",
            "input[name='delivery']": "13:00"
        }
        
        success = await browser.fill_form(form_data)
        print(f"📋 表单填充: {'✅ 成功' if success else '❌ 失败'}")
        
        # 等待一下
        await asyncio.sleep(1)
        
        # 提交表单
        print("📤 提交表单...")
        await browser.click("input[type='submit']")
        
        # 等待响应
        await asyncio.sleep(3)
        
        # 获取页面标题
        title = await browser.get_page_title()
        print(f"📄 页面标题: {title}")
        
        # 截图
        print("📸 截图...")
        await browser.screenshot("demo_screenshot.png")
        
        # 提取数据
        print("📊 提取数据...")
        data = await browser.extract_data({
            "page_title": "title",
            "method": "h1 code",
            "url": "h1 a"
        })
        
        print("📋 提取的数据:")
        for key, value in data.items():
            print(f"  • {key}: {value}")
        
        # 获取系统状态
        print("📊 系统状态:")
        status = await browser.get_system_status()
        for key, value in status.items():
            print(f"  • {key}: {value}")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {str(e)}")
        
    finally:
        # 关闭浏览器
        print("🔄 关闭浏览器...")
        await browser.close()
    
    print()
    print("🎉 浏览器自动化演示完成！")

if __name__ == "__main__":
    asyncio.run(main())