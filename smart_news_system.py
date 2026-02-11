#!/usr/bin/env python3
"""
智能多源新闻系统
优先使用 Tavily + Exa 组合，NewsAPI 作为备用

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import subprocess
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
import time

class SmartNewsSystem:
    """智能多源新闻系统"""
    
    def __init__(self):
        """初始化智能新闻系统"""
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        self.news_summary_file = self.workspace / "smart_news_summary.md"
        self.api_keys = self._load_api_keys()
        
        # API优先级配置
        self.api_priority = {
            'tavily': {
                'name': 'Tavily Search',
                'priority': 1,  # 最高优先级
                'active': True,
                'description': '实时新闻搜索，中文支持优秀'
            },
            'exa': {
                'name': 'Exa Search', 
                'priority': 2,  # 第二优先级
                'active': True,
                'description': '语义搜索，深度内容理解'
            },
            'newsapi': {
                'name': 'NewsAPI',
                'priority': 3,  # 备用
                'active': True,
                'description': '专业新闻API，服务待恢复'
            }
        }
        
        # 设置日志
        self.logger = self._setup_logger()
        
        self.logger.info("🚀 智能多源新闻系统启动...")
        
    def _load_api_keys(self) -> Dict[str, str]:
        """加载API密钥"""
        api_keys = {}
        
        # 加载环境变量
        env_file = self.workspace / ".env_api_keys"
        if env_file.exists():
            with open(env_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if '=' in line and not line.startswith('#'):
                        key, value = line.strip().split('=', 1)
                        api_keys[key] = value
        
        return api_keys
    
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('smart_news_system')
        logger.setLevel(logging.INFO)
        
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
        return logger
    
    def _get_active_apis(self) -> List[str]:
        """获取按优先级排序的活跃API列表"""
        active_apis = []
        for api_name, api_info in sorted(self.api_priority.items(), key=lambda x: x[1]['priority']):
            if api_info['active'] and api_name in self.api_keys and self.api_keys[api_name]:
                active_apis.append(api_name)
        return active_apis
    
    def fetch_from_tavily(self, query: str = "今日新闻 重要事件 最新动态", max_results: int = 6) -> List[Dict[str, Any]]:
        """从Tavily获取新闻"""
        if not self.api_keys.get('TAVILY_API_KEY'):
            self.logger.warning("Tavily API密钥未配置")
            return []
        
        try:
            import requests
            
            url = "https://api.tavily.com/search"
            payload = {
                "query": query,
                "api_key": self.api_keys['TAVILY_API_KEY'],
                "max_results": max_results,
                "search_language": "zh"
            }
            
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            news_items = []
            for result in data.get('results', [])[:max_results]:
                news_item = {
                    'title': result.get('title', ''),
                    'content': result.get('content', ''),
                    'source': result.get('source', 'Tavily'),
                    'url': result.get('url', ''),
                    'api': 'tavily',
                    'timestamp': datetime.now().isoformat()
                }
                news_items.append(news_item)
            
            self.logger.info(f"✅ Tavily获取到 {len(news_items)} 条新闻")
            return news_items
            
        except Exception as e:
            self.logger.error(f"❌ Tavily搜索失败: {e}")
            return []
    
    def fetch_from_exa(self, query: str = "重要新闻 深度分析", max_results: int = 4) -> List[Dict[str, Any]]:
        """从Exa获取新闻"""
        if not self.api_keys.get('EXA_API_KEY'):
            self.logger.warning("Exa API密钥未配置")
            return []
        
        try:
            # 使用Node.js脚本调用Exa API
            import tempfile
            
            exa_request = {
                "query": query,
                "numResults": max_results,
                "contents": {
                    "text": True,
                    "summary": True
                }
            }
            
            with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
                json.dump(exa_request, f)
                temp_file = f.name
            
            script_path = self.workspace / "skills" / "exa-search" / "exa-api.cjs"
            cmd = ["node", str(script_path), "search"]
            
            with open(temp_file, 'r') as f:
                result = subprocess.run(cmd, stdin=f, capture_output=True, text=True, timeout=30)
            
            os.unlink(temp_file)
            
            if result.returncode == 0:
                data = json.loads(result.stdout)
                
                news_items = []
                for item in data.get('results', [])[:max_results]:
                    news_item = {
                        'title': item.get('title', ''),
                        'content': item.get('content', '') or item.get('summary', ''),
                        'source': 'Exa',
                        'url': item.get('url', ''),
                        'api': 'exa',
                        'timestamp': datetime.now().isoformat()
                    }
                    news_items.append(news_item)
                
                self.logger.info(f"✅ Exa获取到 {len(news_items)} 条新闻")
                return news_items
            else:
                self.logger.error(f"❌ Exa API调用失败: {result.stderr}")
                return []
            
        except Exception as e:
            self.logger.error(f"❌ Exa搜索失败: {e}")
            return []
    
    def fetch_from_newsapi(self, max_results: int = 5) -> List[Dict[str, Any]]:
        """从NewsAPI获取新闻（备用）"""
        if not self.api_keys.get('NEWS_API_KEY'):
            self.logger.warning("NewsAPI密钥未配置")
            return []
        
        try:
            import requests
            
            # 尝试多个参数组合
            test_urls = [
                f"https://newsapi.org/v2/top-headlines?country=cn&pageSize={max_results}&apiKey={self.api_keys['NEWS_API_KEY']}",
                f"https://newsapi.org/v2/top-headlines?country=us&pageSize={max_results}&apiKey={self.api_keys['NEWS_API_KEY']}",
                f"https://newsapi.org/v2/everything?q=technology&pageSize={max_results}&apiKey={self.api_keys['NEWS_API_KEY']}"
            ]
            
            news_items = []
            
            for url in test_urls:
                try:
                    response = requests.get(url, timeout=30)
                    response.raise_for_status()
                    
                    data = response.json()
                    
                    if data.get('status') == 'ok':
                        for article in data.get('articles', [])[:max_results//len(test_urls)]:
                            news_item = {
                                'title': article.get('title', ''),
                                'content': article.get('description', ''),
                                'source': article.get('source', {}).get('name', 'NewsAPI'),
                                'url': article.get('url', ''),
                                'api': 'newsapi',
                                'timestamp': datetime.now().isoformat()
                            }
                            news_items.append(news_item)
                        
                        self.logger.info(f"✅ NewsAPI获取到 {len(news_items)} 条新闻")
                        break
                        
                except Exception as e:
                    self.logger.warning(f"NewsAPI尝试失败: {e}")
                    continue
            
            return news_items
            
        except Exception as e:
            self.logger.error(f"❌ NewsAPI搜索失败: {e}")
            return []
    
    def get_smart_news(self) -> Dict[str, Any]:
        """获取智能新闻汇总"""
        self.logger.info("🔍 开始智能新闻获取...")
        
        news_data = {
            'timestamp': datetime.now().isoformat(),
            'active_apis': self._get_active_apis(),
            'sources': {},
            'total_count': 0,
            'system_status': 'healthy'
        }
        
        # 按优先级获取新闻
        if 'tavily' in self._get_active_apis():
            self.logger.info("🌍 从Tavily获取实时新闻...")
            news_data['sources']['tavily'] = self.fetch_from_tavily()
            
        if 'exa' in self._get_active_apis():
            self.logger.info("🔍 从Exa获取深度新闻...")
            news_data['sources']['exa'] = self.fetch_from_exa()
            
        # 如果前两个API都没有获取到足够新闻，尝试备用
        total_news = sum(len(news) for news in news_data['sources'].values())
        if total_news < 3 and 'newsapi' in self._get_active_apis():
            self.logger.info("🔄 使用备用NewsAPI...")
            news_data['sources']['newsapi'] = self.fetch_from_newsapi()
        
        # 统计新闻总数
        news_data['total_count'] = sum(len(news) for news in news_data['sources'].values())
        
        # 检查系统状态
        if news_data['total_count'] == 0:
            news_data['system_status'] = 'warning'
            self.logger.warning("⚠️ 未获取到任何新闻")
        elif news_data['total_count'] < 3:
            news_data['system_status'] = 'partial'
            self.logger.info("📊 部分新闻获取成功")
        else:
            self.logger.info("🎉 新闻获取成功")
        
        return news_data
    
    def generate_news_summary(self, news_data: Dict[str, Any]) -> str:
        """生成新闻汇总"""
        timestamp = datetime.fromisoformat(news_data['timestamp']).strftime('%Y年%m月%d日 %H:%M:%S')
        
        summary = f"""# 📰 智能多源新闻汇总
## 🕒 更新时间: {timestamp}
### 🌍 数据来源: {', '.join(news_data['active_apis'])} 智能聚合
### 🤖 系统状态: {news_data['system_status'].upper()}

"""
        
        # 按来源添加新闻
        for source_name, news_list in news_data['sources'].items():
            if news_list:
                source_info = self.api_priority[source_name]
                source_title = f"### {source_info['name']}"
                if source_name == 'tavily':
                    source_title += " 🌍 实时新闻"
                elif source_name == 'exa':
                    source_title += " 🔍 深度分析"
                elif source_name == 'newsapi':
                    source_title += " 📰 专业备用"
                
                summary += f"{source_title}\n"
                summary += f"*{source_info['description']}*\n\n"
                
                for i, news in enumerate(news_list, 1):
                    summary += f"**{i}. {news['title']}**\n"
                    if news['content']:
                        if len(news['content']) > 100:
                            summary += f"   {news['content'][:100]}...\n"
                        else:
                            summary += f"   {news['content']}\n"
                    if news['url']:
                        summary += f"   🔗: {news['url'][:60]}...\n"
                    summary += "\n"
        
        # 添加统计信息
        summary += f"""### 📊 汇总统计
- **新闻总数**: {news_data['total_count']} 条
- **活跃API**: {len(news_data['active_apis'])} 个 ({', '.join(news_data['active_apis'])})
- **更新时间**: {timestamp}
- **系统状态**: {news_data['system_status'].upper()}

### 🎯 系统特色
- **智能路由**: 自动选择最佳API组合
- **实时优先**: Tavily实时新闻 + Exa深度分析
- **备用机制**: NewsAPI服务待恢复时自动启用
- **中文优化**: 针对中文用户内容优化
- **多源互补**: 减少信息偏差，提高覆盖率

---

*注: 新闻基于智能API路由实时获取，自动选择最优新闻源*
*系统状态: {'🟢 正常' if news_data['system_status'] == 'healthy' else '🟡 部分正常' if news_data['system_status'] == 'partial' else '🔴 异常'}*
*数据源: 按优先级自动选择: Tavily > Exa > NewsAPI*
"""
        
        return summary
    
    def run(self) -> bool:
        """运行新闻系统"""
        try:
            self.logger.info("🚀 智能多源新闻系统启动...")
            
            # 获取智能新闻
            news_data = self.get_smart_news()
            
            # 生成汇总
            summary = self.generate_news_summary(news_data)
            
            # 保存到文件
            with open(self.news_summary_file, 'w', encoding='utf-8') as f:
                f.write(summary)
            
            # 显示结果
            self.logger.info("🎉 智能新闻汇总完成!")
            self.logger.info(f"📊 获取新闻: {news_data['total_count']} 条")
            self.logger.info(f"🌍 活跃API: {', '.join(news_data['active_apis'])}")
            self.logger.info(f"📄 文件位置: {self.news_summary_file}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"❌ 新闻系统运行失败: {e}")
            return False

def main():
    """主函数"""
    print("🚀 启动智能多源新闻系统...")
    
    news_system = SmartNewsSystem()
    
    # 显示系统配置
    print("📊 系统配置:")
    for api_name, api_info in news_system.api_priority.items():
        status = "✅" if api_info['active'] else "❌"
        print(f"   {status} {api_info['name']} (优先级: {api_info['priority']})")
    
    # 显示活跃API
    active_apis = news_system._get_active_apis()
    print(f"🌍 活跃API: {', '.join(active_apis)}")
    
    # 运行系统
    success = news_system.run()
    
    if success:
        print("🎉 系统运行完成!")
        print("📖 查看新闻汇总:")
        with open(news_system.news_summary_file, 'r', encoding='utf-8') as f:
            content = f.read()
            print("\n" + "="*60)
            print(content[:800] + "..." if len(content) > 800 else content)
            print("="*60)
    else:
        print("❌ 系统运行失败")
    
    return success

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)