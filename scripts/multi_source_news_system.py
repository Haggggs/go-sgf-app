#!/usr/bin/env python3
"""
多源新闻汇总系统
使用Tavily、NewsAPI、Exa三个API获取综合新闻信息

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import requests
import os
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import logging
from dataclasses import dataclass

@dataclass
class NewsItem:
    """新闻条目数据类"""
    title: str
    content: str
    source: str
    category: str
    publish_time: str
    url: str
    api_source: str
    score: float = 0.0

class MultiSourceNewsSystem:
    """多源新闻汇总系统"""
    
    def __init__(self):
        """初始化多源新闻系统"""
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 设置日志
        self.logger = self._setup_logger()
        
        # 加载API密钥
        self.api_keys = self._load_api_keys()
        
        # 初始化各个新闻源
        self.sources = {
            'tavily': self._init_tavily(),
            'newsapi': self._init_newsapi(),
            'exa': self._init_exa()
        }
        
        self.logger.info("多源新闻系统初始化完成")
    
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('multi_news_system')
        logger.setLevel(logging.INFO)
        
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
        return logger
    
    def _load_api_keys(self) -> Dict[str, str]:
        """加载API密钥"""
        env_path = self.workspace / '.env'
        if env_path.exists():
            with open(env_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            api_keys = {}
            for line in content.strip().split('\n'):
                if '=' in line and not line.startswith('#'):
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    
                    if key == 'TAVILY_API_KEY':
                        api_keys['tavily'] = value
                    elif key == 'NEWS_API_KEY':
                        api_keys['newsapi'] = value
                    elif key == 'EXA_API_KEY':
                        api_keys['exa'] = value
            
            return api_keys
        
        return {}
    
    def _init_tavily(self) -> Dict:
        """初始化Tavily配置"""
        return {
            'name': 'Tavily Search',
            'base_url': 'https://api.tavily.com/search',
            'api_key': self.api_keys.get('tavily'),
            'strengths': ['实时新闻', '网络搜索', '中文支持良好'],
            'limitation': '非专业新闻API'
        }
    
    def _init_newsapi(self) -> Dict:
        """初始化NewsAPI配置"""
        return {
            'name': 'NewsAPI',
            'base_url': 'https://newsapi.org/v2',
            'api_key': self.api_keys.get('newsapi'),
            'strengths': ['专业新闻', '分类明确', '中文支持'],
            'limitation': '主要依赖官方媒体'
        }
    
    def _init_exa(self) -> Dict:
        """初始化Exa配置"""
        return {
            'name': 'Exa Search',
            'base_url': None,  # 使用Node.js脚本
            'api_key': self.api_keys.get('exa'),
            'strengths': ['语义搜索', '内容发现', '深度理解'],
            'limitation': '需要JSON格式请求'
        }
    
    def get_tavily_news(self, query: str = "今日新闻", max_results: int = 10) -> List[NewsItem]:
        """使用Tavily获取新闻"""
        if not self.sources['tavily']['api_key']:
            self.logger.warning("Tavily API密钥未配置")
            return []
        
        try:
            url = self.sources['tavily']['base_url']
            payload = {
                "query": query,
                "api_key": self.sources['tavily']['api_key'],
                "max_results": max_results,
                "search_language": "zh"
            }
            
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            news_items = []
            
            for result in data.get('results', [])[:max_results]:
                news_item = NewsItem(
                    title=result.get('title', ''),
                    content=result.get('content', ''),
                    source='Tavily',
                    category='综合',
                    publish_time=datetime.now().isoformat(),
                    url=result.get('url', ''),
                    api_source='tavily',
                    score=result.get('score', 0.0)
                )
                news_items.append(news_item)
            
            self.logger.info(f"Tavily获取到 {len(news_items)} 条新闻")
            return news_items
            
        except Exception as e:
            self.logger.error(f"Tavily搜索失败: {e}")
            return []
    
    def get_newsapi_news(self, country: str = 'cn', category: str = 'general', max_results: int = 10) -> List[NewsItem]:
        """使用NewsAPI获取新闻"""
        if not self.sources['newsapi']['api_key']:
            self.logger.warning("NewsAPI密钥未配置")
            return []
        
        try:
            url = f"{self.sources['newsapi']['base_url']}/top-headlines"
            params = {
                'country': country,
                'category': category,
                'pageSize': max_results,
                'apiKey': self.sources['newsapi']['api_key'],
                'language': 'zh'
            }
            
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            news_items = []
            
            for article in data.get('articles', [])[:max_results]:
                news_item = NewsItem(
                    title=article.get('title', ''),
                    content=article.get('description', ''),
                    source=article.get('source', {}).get('name', 'NewsAPI'),
                    category=category,
                    publish_time=datetime.now().isoformat(),
                    url=article.get('url', ''),
                    api_source='newsapi'
                )
                news_items.append(news_item)
            
            self.logger.info(f"NewsAPI获取到 {len(news_items)} 条新闻")
            return news_items
            
        except Exception as e:
            self.logger.error(f"NewsAPI搜索失败: {e}")
            return []
    
    def get_exa_news(self, query: str = "今日新闻", max_results: int = 5) -> List[NewsItem]:
        """使用Exa API获取新闻"""
        if not self.sources['exa']['api_key']:
            self.logger.warning("Exa API密钥未配置")
            return []
        
        try:
            # 使用Node.js脚本调用Exa API
            import subprocess
            import tempfile
            
            # 构建Exa请求
            exa_request = {
                "query": query,
                "numResults": max_results,
                "contents": {
                    "text": True,
                    "summary": True
                }
            }
            
            # 使用临时文件传递JSON
            with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
                json.dump(exa_request, f)
                temp_file = f.name
            
            # 调用Exa API脚本
            script_path = self.workspace / "skills" / "exa-search" / "exa-api.cjs"
            cmd = ["node", str(script_path), "search"]
            
            with open(temp_file, 'r') as f:
                result = subprocess.run(cmd, stdin=f, capture_output=True, text=True, timeout=30)
            
            # 清理临时文件
            os.unlink(temp_file)
            
            if result.returncode == 0:
                data = json.loads(result.stdout)
                news_items = []
                
                for item in data.get('results', [])[:max_results]:
                    news_item = NewsItem(
                        title=item.get('title', ''),
                        content=item.get('content', ''),
                        source='Exa',
                        category='语义',
                        publish_time=datetime.now().isoformat(),
                        url=item.get('url', ''),
                        api_source='exa',
                        score=item.get('score', 0.0)
                    )
                    news_items.append(news_item)
                
                self.logger.info(f"Exa获取到 {len(news_items)} 条新闻")
                return news_items
            else:
                self.logger.error(f"Exa API调用失败: {result.stderr}")
                return []
            
        except Exception as e:
            self.logger.error(f"Exa搜索失败: {e}")
            return []
    
    def get_comprehensive_news(self) -> Dict[str, List[NewsItem]]:
        """获取综合新闻，使用所有三个API"""
        self.logger.info("开始获取综合新闻...")
        
        all_news = {
            'international': [],
            'domestic': [],
            'technology': [],
            'sports': [],
            'finance': [],
            'politics': []
        }
        
        # 使用Tavily获取综合新闻
        tavily_news = self.get_tavily_news("今日新闻 国际头条", 8)
        all_news['international'].extend(tavily_news)
        
        # 使用NewsAPI分类获取新闻
        all_news['domestic'] = self.get_newsapi_news(country='cn', category='general', max_results=10)
        all_news['technology'] = self.get_newsapi_news(country='cn', category='technology', max_results=5)
        all_news['sports'] = self.get_newsapi_news(country='cn', category='sports', max_results=5)
        all_news['finance'] = self.get_newsapi_news(country='cn', category='business', max_results=5)
        
        # 使用Exa获取深度语义新闻
        exa_news = self.get_exa_news("重要新闻 深度报道", 5)
        all_news['politics'].extend(exa_news)
        
        return all_news
    
    def deduplicate_news(self, news_list: List[NewsItem]) -> List[NewsItem]:
        """新闻去重"""
        seen_titles = set()
        unique_news = []
        
        for news in news_list:
            if news.title not in seen_titles:
                seen_titles.add(news.title)
                unique_news.append(news)
        
        return unique_news
    
    def generate_news_summary(self) -> str:
        """生成新闻汇总"""
        self.logger.info("生成新闻汇总...")
        
        # 获取综合新闻
        news_by_category = self.get_comprehensive_news()
        
        # 去重处理
        for category, news_list in news_by_category.items():
            news_by_category[category] = self.deduplicate_news(news_list)
        
        # 生成汇总内容
        summary = f"""📰 **多源新闻汇总 - {datetime.now().strftime('%Y年%m月%d日')}**

### 🌍 国际头条 ({len(news_by_category['international'])}条)
"""
        
        for i, news in enumerate(news_by_category['international'][:5], 1):
            summary += f"{i}. **{news.title}**\n   {news.content[:100]}...\n   来源: {news.source}\n\n"
        
        summary += f"""### 🇨🇳 国内要闻 ({len(news_by_category['domestic'])}条)
"""
        
        for i, news in enumerate(news_by_category['domestic'][:5], 1):
            summary += f"{i}. **{news.title}**\n   {news.content[:100]}...\n   来源: {news.source}\n\n"
        
        summary += f"""### 💻 科技新闻 ({len(news_by_category['technology'])}条)
"""
        
        for i, news in enumerate(news_by_category['technology'][:3], 1):
            summary += f"{i}. **{news.title}**\n   {news.content[:100]}...\n   来源: {news.source}\n\n"
        
        summary += f"""### ⚽ 体育新闻 ({len(news_by_category['sports'])}条)
"""
        
        for i, news in enumerate(news_by_category['sports'][:3], 1):
            summary += f"{i}. **{news.title}**\n   {news.content[:100]}...\n   来源: {news.source}\n\n"
        
        summary += f"""### 💰 财经新闻 ({len(news_by_category['finance'])}条)
"""
        
        for i, news in enumerate(news_by_category['finance'][:3], 1):
            summary += f"{i}. **{news.title}**\n   {news.content[:100]}...\n   来源: {news.source}\n\n"
        
        summary += f"""### 🏛️ 时政新闻 ({len(news_by_category['politics'])}条)
"""
        
        for i, news in enumerate(news_by_category['politics'][:3], 1):
            summary += f"{i}. **{news.title}**\n   {news.content[:100]}...\n   来源: {news.source}\n\n"
        
        # 统计信息
        total_news = sum(len(news_list) for news_list in news_by_category.values())
        summary += f"""---

**📊 汇总统计**
- **总新闻数**: {total_news}条
- **新闻来源**: Tavily + NewsAPI + Exa 三源聚合
- **更新时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **去重状态**: 已智能去重

*注：以上新闻为多源聚合结果，覆盖实时新闻、专业资讯和深度内容*"""
        
        return summary
    
    def get_system_status(self) -> Dict[str, Any]:
        """获取系统状态"""
        status = {
            'apis': {},
            'timestamp': datetime.now().isoformat(),
            'total_api_keys': len(self.api_keys),
            'active_sources': 0
        }
        
        for source_name, source_config in self.sources.items():
            status['apis'][source_name] = {
                'name': source_config['name'],
                'configured': bool(source_config['api_key']),
                'strengths': source_config['strengths'],
                'limitation': source_config.get('limitation', '')
            }
            if source_config['api_key']:
                status['active_sources'] += 1
        
        status['health'] = 'excellent' if status['active_sources'] == 3 else 'partial'
        
        return status

def main():
    """主函数"""
    print("🚀 启动多源新闻汇总系统...")
    
    news_system = MultiSourceNewsSystem()
    
    # 检查系统状态
    status = news_system.get_system_status()
    print(f"📊 系统状态: {status['health']}")
    print(f"🔧 活跃API: {status['active_sources']}/3")
    
    if status['health'] == 'excellent':
        print("✅ 所有API配置正常，开始获取新闻...")
        
        # 生成新闻汇总
        summary = news_system.generate_news_summary()
        
        # 保存汇总
        summary_file = "/Users/galthran2027/.openclaw/workspace/multi_source_news_summary.md"
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(summary)
        
        print(f"📄 新闻汇总已保存: {summary_file}")
        print("\n" + "="*50)
        print(summary[:500] + "..." if len(summary) > 500 else summary)
        print("="*50)
        
    else:
        print("❌ 部分API配置异常，请检查API密钥配置")

if __name__ == "__main__":
    main()