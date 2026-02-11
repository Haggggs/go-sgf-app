#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
实时新闻汇总系统配置文件
管理API密钥、搜索参数和系统设置
"""

import json
import os
from datetime import datetime

class NewsSystemConfig:
    """新闻系统配置管理"""
    
    def __init__(self):
        self.config_dir = "/Users/galthran2027/.openclaw/workspace"
        self.config_file = os.path.join(self.config_dir, "news_system_config.json")
        self.backup_dir = os.path.join(self.config_dir, "config_backups")
        
        # 确保备份目录存在
        os.makedirs(self.backup_dir, exist_ok=True)
        
        # 默认配置
        self.default_config = {
            "api_settings": {
                "newsapi": {
                    "enabled": True,
                    "api_key": "509cf83cad714347a2c319ff227b16fe",
                    "base_url": "https://newsapi.org/v2",
                    "max_results": 10,
                    "timeout": 15,
                    "languages": ["zh", "en"],
                    "categories": ["general", "technology", "business", "science", "sports", "entertainment", "health"]
                },
                "tavily": {
                    "enabled": True,
                    "api_key": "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",
                    "base_url": "https://api.tavily.ai/v1/search",
                    "max_results": 10,
                    "timeout": 15,
                    "domains": ["bbc.com", "reuters.com", "ap.org", "cnn.com", "theguardian.com", "nytimes.com"]
                },
                "exa": {
                    "enabled": True,
                    "script_path": "/Users/galthran2027/.agents/skills/exa-search/exa-api.cjs",
                    "max_results": 10,
                    "timeout": 30,
                    "categories": ["news", "research", "general"]
                }
            },
            "system_settings": {
                "auto_update": False,
                "update_interval": 30,  # 分钟
                "max_news_per_category": 20,
                "deduplication": True,
                "language_filter": ["zh", "en"],
                "time_filter": "24h",  # 24小时内
                "output_formats": ["html", "json"],
                "save_directory": "/Users/galthran2027/.openclaw/workspace/reports"
            },
            "news_categories": {
                "international": {"name": "国际新闻", "keywords": ["国际", "world", "global", "international"]},
                "domestic": {"name": "国内新闻", "keywords": ["国内", "china", "国家", "local"]},
                "tech": {"name": "科技新闻", "keywords": ["科技", "tech", "technology", "AI", "digital", "computer"]},
                "business": {"name": "商业财经", "keywords": ["商业", "business", "finance", "经济", "market", "stock"]},
                "sports": {"name": "体育新闻", "keywords": ["体育", "sports", "足球", "篮球", "奥运", "game"]},
                "entertainment": {"name": "娱乐新闻", "keywords": ["娱乐", "entertainment", "电影", "music", "celebrity"]},
                "health": {"name": "健康医疗", "keywords": ["健康", "health", "医疗", "医学", "covid", "vaccine"]},
                "science": {"name": "科学研究", "keywords": ["科学", "science", "研究", "research", "discovery", "太空"]},
                "politics": {"name": "政治新闻", "keywords": ["政治", "politics", "政府", "government", "政策", "选举"]}
            },
            "search_queries": {
                "general": ["最新新闻", "latest news", "current events"],
                "breaking": ["突发新闻", "breaking news", "breaking stories"],
                "technology": ["科技新闻", "technology news", "AI", "人工智能"],
                "business": ["商业新闻", "business news", "财经", "economy"],
                "international": ["国际新闻", "world news", "global events"]
            },
            "priority_settings": {
                "source_priority": ["reuters.com", "bbc.com", "ap.org", "cnn.com", "theguardian.com"],
                "language_priority": ["zh", "en"],
                "time_weight": 0.7,  # 时间权重
                "relevance_weight": 0.3  # 相关性权重
            },
            "report_settings": {
                "include_sources": True,
                "include_timestamps": True,
                "include_categories": True,
                "include_scores": True,
                "sort_by": "time",  # time, relevance, category
                "max_title_length": 100,
                "max_content_length": 300
            }
        }
        
        self.config = self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                print("✅ 配置文件加载成功")
                return config
            except Exception as e:
                print(f"❌ 配置文件加载失败: {e}")
                print("使用默认配置")
                return self.default_config
        else:
            print("📝 创建默认配置文件")
            self.save_config(self.default_config)
            return self.default_config
    
    def save_config(self, config=None):
        """保存配置文件"""
        if config is None:
            config = self.config
        
        # 创建备份
        if os.path.exists(self.config_file):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = os.path.join(self.backup_dir, f"config_backup_{timestamp}.json")
            with open(self.config_file, 'r', encoding='utf-8') as f:
                backup_data = f.read()
            with open(backup_file, 'w', encoding='utf-8') as f:
                f.write(backup_data)
        
        # 保存新配置
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        
        print("✅ 配置文件保存成功")
    
    def get_api_config(self, api_name):
        """获取特定API的配置"""
        return self.config.get("api_settings", {}).get(api_name, {})
    
    def get_system_config(self):
        """获取系统配置"""
        return self.config.get("system_settings", {})
    
    def get_news_categories(self):
        """获取新闻分类配置"""
        return self.config.get("news_categories", {})
    
    def get_search_queries(self):
        """获取搜索查询配置"""
        return self.config.get("search_queries", {})
    
    def update_api_config(self, api_name, new_config):
        """更新API配置"""
        if "api_settings" not in self.config:
            self.config["api_settings"] = {}
        
        self.config["api_settings"][api_name] = new_config
        self.save_config()
        print(f"✅ {api_name} 配置已更新")
    
    def enable_api(self, api_name):
        """启用特定API"""
        api_config = self.get_api_config(api_name)
        if api_config:
            api_config["enabled"] = True
            self.update_api_config(api_name, api_config)
    
    def disable_api(self, api_name):
        """禁用特定API"""
        api_config = self.get_api_config(api_name)
        if api_config:
            api_config["enabled"] = False
            self.update_api_config(api_name, api_config)
    
    def validate_config(self):
        """验证配置文件"""
        errors = []
        
        # 检查API配置
        api_settings = self.config.get("api_settings", {})
        
        for api_name, api_config in api_settings.items():
            if api_config.get("enabled", False):
                # 检查必需字段
                required_fields = ["api_key", "base_url", "max_results"]
                for field in required_fields:
                    if field not in api_config:
                        errors.append(f"{api_name}: 缺少必需字段 {field}")
                
                # 检查API密钥格式
                api_key = api_config.get("api_key", "")
                if not api_key or len(api_key) < 10:
                    errors.append(f"{api_name}: API密钥无效")
        
        # 检查系统配置
        system_config = self.get_system_config()
        if "save_directory" not in system_config:
            errors.append("系统配置: 缺少保存目录设置")
        
        # 检查目录是否存在
        save_dir = system_config.get("save_directory", "")
        if save_dir and not os.path.exists(save_dir):
            try:
                os.makedirs(save_dir, exist_ok=True)
                print(f"📁 创建保存目录: {save_dir}")
            except Exception as e:
                errors.append(f"无法创建保存目录: {e}")
        
        if errors:
            print("❌ 配置验证失败:")
            for error in errors:
                print(f"   {error}")
            return False
        else:
            print("✅ 配置验证通过")
            return True
    
    def reset_to_defaults(self):
        """重置为默认配置"""
        confirm = input("确定要重置所有配置吗？这将删除当前配置文件。(y/N): ").strip().lower()
        if confirm == 'y':
            self.config = self.default_config.copy()
            self.save_config()
            print("✅ 配置已重置为默认值")
            return True
        else:
            print("❌ 取消重置")
            return False
    
    def export_config(self, filename=None):
        """导出配置文件"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(self.config_dir, f"news_config_export_{timestamp}.json")
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 配置已导出到: {filename}")
        return filename
    
    def import_config(self, filename):
        """导入配置文件"""
        if not os.path.exists(filename):
            print(f"❌ 配置文件不存在: {filename}")
            return False
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                imported_config = json.load(f)
            
            # 验证导入的配置
            self.config = imported_config
            if self.validate_config():
                self.save_config()
                print(f"✅ 配置已从 {filename} 导入")
                return True
            else:
                print(f"❌ 导入的配置验证失败")
                return False
                
        except Exception as e:
            print(f"❌ 导入配置失败: {e}")
            return False
    
    def display_config(self):
        """显示当前配置"""
        print("\n📋 当前新闻系统配置:")
        print("=" * 50)
        
        # API设置
        print("🔧 API设置:")
        for api_name, api_config in self.config.get("api_settings", {}).items():
            status = "✅ 启用" if api_config.get("enabled", False) else "❌ 禁用"
            print(f"   {api_name}: {status} (最大结果: {api_config.get('max_results', 0)})")
        
        # 系统设置
        print("\n⚙️ 系统设置:")
        system_config = self.get_system_config()
        print(f"   自动更新: {'是' if system_config.get('auto_update', False) else '否'}")
        print(f"   更新间隔: {system_config.get('update_interval', 0)} 分钟")
        print(f"   保存目录: {system_config.get('save_directory', 'N/A')}")
        print(f"   去重功能: {'是' if system_config.get('deduplication', False) else '否'}")
        
        # 新闻分类
        print(f"\n📰 新闻分类: {len(self.get_news_categories())} 个")
        categories = self.get_news_categories()
        for category, cat_info in categories.items():
            print(f"   {category}: {cat_info.get('name', 'N/A')}")
        
        print("=" * 50)
    
    def create_sample_queries(self):
        """创建示例查询配置"""
        queries = {
            "热点话题": ["热门新闻", "trending news", "breaking news"],
            "科技前沿": ["AI新闻", "人工智能", "technology breakthrough"],
            "财经资讯": ["股市", "market news", "economic news"],
            "国际政治": ["国际关系", "world politics", "global affairs"],
            "健康医疗": ["健康新闻", "medical news", "healthcare"],
            "体育赛事": ["体育新闻", "sports news", "比赛结果"],
            "娱乐八卦": ["娱乐新闻", "celebrity news", "电影电视"]
        }
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(self.config_dir, f"sample_queries_{timestamp}.json")
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(queries, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 示例查询已保存到: {filename}")
        return filename

def main():
    """主函数 - 配置管理工具"""
    print("🔧 新闻系统配置管理工具")
    print("=" * 40)
    
    config_manager = NewsSystemConfig()
    
    while True:
        print("\n📋 可用操作:")
        print("1. 显示当前配置")
        print("2. 验证配置")
        print("3. 启用/禁用API")
        print("4. 导出配置")
        print("5. 导入配置")
        print("6. 重置配置")
        print("7. 创建示例查询")
        print("8. 更新配置")
        print("9. 退出")
        
        choice = input("\n请选择操作 (1-9): ").strip()
        
        if choice == "1":
            config_manager.display_config()
        
        elif choice == "2":
            if config_manager.validate_config():
                print("✅ 配置验证通过")
            else:
                print("❌ 配置验证失败")
        
        elif choice == "3":
            print("\n可用API:")
            apis = ["newsapi", "tavily", "exa"]
            for api in apis:
                status = "已启用" if config_manager.get_api_config(api).get("enabled", False) else "已禁用"
                print(f"  {api}: {status}")
            
            api_choice = input("\n选择API (newsapi/tavily/exa): ").strip()
            if api_choice in apis:
                action = input(f"操作 (启用/禁用 {api_choice}): ").strip()
                if action == "启用":
                    config_manager.enable_api(api_choice)
                elif action == "禁用":
                    config_manager.disable_api(api_choice)
        
        elif choice == "4":
            filename = input("输入导出文件名 (默认自动生成): ").strip()
            config_manager.export_config(filename if filename else None)
        
        elif choice == "5":
            filename = input("输入导入文件名: ").strip()
            config_manager.import_config(filename)
        
        elif choice == "6":
            config_manager.reset_to_defaults()
        
        elif choice == "7":
            config_manager.create_sample_queries()
        
        elif choice == "8":
            config_manager.display_config()
            print("\n使用文本编辑器手动编辑配置文件，然后选择选项2验证配置。")
        
        elif choice == "9":
            print("👋 退出配置管理")
            break
        
        else:
            print("❌ 无效选择，请重试")

if __name__ == "__main__":
    main()