# exa-search API密钥配置脚本
# 用途：自动配置exa-search API密钥
# 创建时间：2026年2月11日 00:15

import os
import json
from datetime import datetime

def setup_exa_api_key():
    """设置exa-search API密钥"""
    api_key = "1d85c212-e535-4606-a452-1625f85820e3"
    workspace = "/Users/galthran2027/.openclaw/workspace"
    
    print("🔧 配置exa-search API密钥...")
    
    # 1. 保存API密钥到文件
    with open(f"{workspace}/exa_api_key.txt", "w") as f:
        f.write(api_key)
    print("✅ API密钥已保存到 exa_api_key.txt")
    
    # 2. 创建备份
    with open(f"{workspace}/exa_api_key_backup.txt", "w") as f:
        f.write(api_key)
    print("✅ 备份文件已创建")
    
    # 3. 更新配置文件
    config_file = f"{workspace}/news_system_config.json"
    if os.path.exists(config_file):
        with open(config_file, "r", encoding="utf-8") as f:
            config = json.load(f)
        
        config["api_settings"]["exa"]["api_key"] = api_key
        config["api_settings"]["exa"]["enabled"] = True
        
        with open(config_file, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        
        print("✅ 系统配置已更新")
    
    # 4. 创建使用示例
    examples = """# exa-search API使用示例
# API密钥：1d85c212-e535-4606-a452-1625f85820e3

## 基本搜索
import requests

url = "https://api.exa.ai/v1/search"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer 1d85c212-e535-4606-a452-1625f85820e3"
}
data = {
    "query": "latest AI research",
    "numResults": 10
}

response = requests.post(url, headers=headers, json=data)
results = response.json()
print(results)

## 在新闻系统中使用
# exa-search会自动使用配置的API密钥进行语义搜索
"""
    
    with open(f"{workspace}/exa_api_usage_example.py", "w", encoding="utf-8") as f:
        f.write(examples)
    
    print("✅ 使用示例已创建")
    print("🎉 exa-search API密钥配置完成！")
    
    return True

if __name__ == "__main__":
    setup_exa_api_key()