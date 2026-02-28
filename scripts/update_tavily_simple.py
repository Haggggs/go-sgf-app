#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Tavily API配置更新器 - 简化版本
"""

import os
import json
import shutil
from pathlib import Path
from datetime import datetime

def update_tavily_skill_config():
    """更新Tavily搜索技能配置"""
    print("🔧 更新Tavily搜索技能配置...")
    
    skill_dir = Path("/Users/galthran2027/.openclaw/workspace/skills/tavily-search-skill")
    config_file = skill_dir / "__init__.py"
    
    if not config_file.exists():
        print("❌ Tavily搜索技能文件不存在")
        return False
    
    # 读取技能文件
    with open(config_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 新的API key
    new_api_key = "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"
    
    # 更新默认配置中的API key
    old_default_key_line = '            "api_key": None,                    # Tavily API密钥'
    new_default_key_line = f'            "api_key": "{new_api_key}",                    # Tavily API密钥'
    
    if old_default_key_line in content:
        content = content.replace(old_default_key_line, new_default_key_line)
        print("✅ 默认配置已更新")
    else:
        print("⚠️ 默认配置未找到，可能已更新")
    
    # 备份原文件
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = skill_dir / f"__init__.py.backup_{timestamp}"
    shutil.copy2(config_file, backup_file)
    print(f"✅ 原文件已备份到: {backup_file}")
    
    # 写入更新后的文件
    with open(config_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✅ Tavily搜索技能配置已更新")
    return True

def create_tavily_env_file():
    """创建Tavily环境变量文件"""
    print("🌐 创建Tavily环境变量文件...")
    
    env_file = Path("/Users/galthran2027/.openclaw/workspace/.env")
    api_key = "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"
    
    env_content = f"""# Tavily API配置
TAVILY_API_KEY={api_key}

# 创建时间: 2026年2月10日 20:20
# 用途: Tavily搜索API认证
"""
    
    # 备份现有环境文件
    if env_file.exists():
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_file = Path(f"/Users/galthran2027/.openclaw/workspace/.env.backup_{timestamp}")
        shutil.copy2(env_file, backup_file)
        print(f"✅ 现有环境文件已备份到: {backup_file}")
    
    # 写入新的环境文件
    with open(env_file, 'w', encoding='utf-8') as f:
        f.write(env_content)
    
    print("✅ Tavily环境变量文件已创建")
    return True

def test_tavily_api():
    """测试Tavily API连接"""
    print("🧪 测试Tavily API连接...")
    
    api_key = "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"
    url = "https://api.tavily.ai/v1/search"
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    data = {
        "query": "test search",
        "max_results": 1
    }
    
    try:
        import requests
        response = requests.post(url, headers=headers, json=data, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Tavily API连接成功")
            if result.get('results'):
                title = result['results'][0].get('title', 'N/A')
                print(f"📝 测试搜索结果: {title}")
            return True
        else:
            print(f"❌ Tavily API连接失败: {response.status_code}")
            print(f"📋 错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Tavily API测试异常: {e}")
        return False

def main():
    """主函数"""
    print("🎵 Tavily API配置更新器")
    print("=" * 60)
    print("🔧 更新Tavily搜索技能配置")
    print("🌐 创建环境变量文件")
    print("🧪 测试API连接")
    print("=" * 60)
    
    # 更新技能配置
    update_tavily_skill_config()
    
    # 创建环境变量文件
    create_tavily_env_file()
    
    # 测试API连接
    print("\n🧪 测试Tavily API连接...")
    success = test_tavily_api()
    
    if success:
        print("\n🎉 Tavily API配置更新完成！")
        print("✅ 配置文件已更新")
        print("✅ 环境变量已设置")
        print("✅ API连接测试成功")
        print("🚀 Tavily搜索功能现在可以正常使用")
    else:
        print("\n❌ Tavily API配置更新失败")
        print("⚠️ 请检查API key和网络连接")
    
    return success

if __name__ == "__main__":
    main()