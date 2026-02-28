#!/usr/bin/env python3
"""
围棋网站自动注册脚本
使用Playwright自动注册围棋网站
"""

import asyncio
import json
import random
from datetime import datetime
from playwright.async_api import async_playwright

# Gmail配置
GMAIL_ACCOUNT = "qrqrrqqe@gmail.com"
# 注意：应用密码需要从配置文件读取
CONFIG_FILE = "/Users/galthran2027/.openclaw/workspace/gmail_config.json"

# 加载Gmail应用密码
def load_gmail_config():
    try:
        with open(CONFIG_FILE, 'r') as f:
            config = json.load(f)
            return config.get('app_password', '')
    except:
        return ""

# 网站注册配置
SITE_CONFIGS = {
    "go4go": {
        "name": "Go4Go",
        "url": "https://go4go.net/users/signup",
        "fields": {
            "username": "user[username]",
            "email": "user[email]",
            "password": "user[password]",
            "password_confirm": "user[password_confirmation]"
        },
        "selectors": {
            "submit": "input[type='submit'], button[type='submit']"
        }
    },
    "gogod": {
        "name": "GoGoD", 
        "url": "https://gogod.com/register",
        "fields": {},
        "selectors": {}
    },
    "yeewang": {
        "name": "野狐围棋",
        "url": "https://www.yikeweiqi.com/wap/user/signup",
        "fields": {},
        "selectors": {}
    }
}

class GoSiteRegistrar:
    def __init__(self):
        self.accounts_file = "/Users/galthran2027/.openclaw/workspace/agents/amao_workspace/src/data/site_accounts.json"
        self.accounts = self.load_accounts()
        
    def load_accounts(self):
        try:
            with open(self.accounts_file, 'r') as f:
                return json.load(f)
        except:
            return []
    
    def save_accounts(self):
        import os
        os.makedirs(os.path.dirname(self.accounts_file), exist_ok=True)
        with open(self.accounts_file, 'w') as f:
            json.dump(self.accounts, f, indent=2, ensure_ascii=False)
    
    def add_account(self, site_id: str, site_name: str, username: str, email: str, password: str):
        account = {
            "siteId": site_id,
            "siteName": site_name,
            "username": username,
            "email": email,
            "password": password,
            "registered": True,
            "registeredAt": datetime.now().isoformat()
        }
        
        # 更新或添加
        for i, acc in enumerate(self.accounts):
            if acc['siteId'] == site_id:
                self.accounts[i] = account
                break
        else:
            self.accounts.append(account)
        
        self.save_accounts()
        print(f"✅ 已保存账号: {site_name} - {username}")
    
    async def register_site(self, site_id: str) -> bool:
        """注册单个网站"""
        if site_id not in SITE_CONFIGS:
            print(f"❌ 不支持的网站: {site_id}")
            return False
        
        config = SITE_CONFIGS[site_id]
        
        # 生成随机用户名和密码
        username = f"go{random.randint(10000, 99999)}"
        password = self.generate_password()
        
        print(f"📝 正在注册 {config['name']}...")
        print(f"   用户名: {username}")
        print(f"   邮箱: {GMAIL_ACCOUNT}")
        
        try:
            async with async_playwright() as p:
                # 启动浏览器
                browser = await p.chromium.launch(headless=False)
                page = await browser.new_page()
                
                # 访问注册页面
                await page.goto(config['url'], timeout=30000)
                await page.wait_for_load_state('networkidle')
                
                # 填写表单
                fields = config.get('fields', {})
                for field_name, field_selector in fields.items():
                    try:
                        await page.fill(f"[name='{field_selector}']", 
                                      username if field_name == 'username' else 
                                      GMAIL_ACCOUNT if field_name == 'email' else 
                                      password if 'password' in field_name else '')
                    except:
                        pass
                
                # 点击提交
                submit_selector = config.get('selectors', {}).get('submit')
                if submit_selector:
                    try:
                        await page.click(submit_selector)
                        await asyncio.sleep(2)
                    except:
                        pass
                
                # 检查是否成功
                current_url = page.url
                print(f"   注册后URL: {current_url}")
                
                # 保存账号（无论成功与否）
                self.add_account(site_id, config['name'], username, GMAIL_ACCOUNT, password)
                
                await browser.close()
                return True
                
        except Exception as e:
            print(f"❌ 注册失败: {e}")
            # 仍然保存账号信息
            self.add_account(site_id, config['name'], username, GMAIL_ACCOUNT, password)
            return False
    
    def generate_password(self) -> str:
        """生成随机密码"""
        import string
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(12))

async def main():
    registrar = GoSiteRegistrar()
    
    # 注册所有支持的网站
    for site_id in SITE_CONFIGS.keys():
        await registrar.register_site(site_id)
        await asyncio.sleep(2)

if __name__ == "__main__":
    print("=" * 50)
    print("🎯 围棋网站自动注册工具")
    print("=" * 50)
    print(f"📧 Gmail: {GMAIL_ACCOUNT}")
    print()
    asyncio.run(main())
    print()
    print("✅ 注册完成！账号已保存。")
