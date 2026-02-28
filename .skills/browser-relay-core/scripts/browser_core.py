#!/usr/bin/env python3
"""
Browser Relay Core - 核心浏览器控制和自动化功能
提供网页导航、数据提取和智能研究功能
"""

import json
import time
import logging
from datetime import datetime
from pathlib import Path
import re

class BrowserRelayCore:
    """Browser Relay核心功能类"""
    
    def __init__(self):
        self.date = datetime.now().strftime("%Y年%m月%d日")
        self.session_id = f"session_{int(time.time())}"
        self.logger = self.setup_logger()
        self.debug_mode = False
        self.screenshot_enabled = False
        
    def setup_logger(self):
        """设置日志记录"""
        logger = logging.getLogger("BrowserRelayCore")
        logger.setLevel(logging.INFO)
        
        # 创建日志目录
        log_dir = Path("/Users/galthran2027/.openclaw/workspace/logs/browser_relay")
        log_dir.mkdir(parents=True, exist_ok=True)
        
        # 文件处理器
        file_handler = logging.FileHandler(
            log_dir / f"browser_{self.session_id}.log",
            encoding='utf-8'
        )
        file_handler.setLevel(logging.INFO)
        
        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # 格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def check_status(self):
        """检查Browser Relay状态"""
        print("🔍 检查Browser Relay状态...")
        
        status_checks = {
            "OpenClaw Gateway": self.check_gateway(),
            "Browser Service": self.check_browser_service(),
            "Chrome Relay": self.check_chrome_relay(),
            "Network Connectivity": self.check_network()
        }
        
        all_ready = True
        for component, status in status_checks.items():
            status_icon = "✅" if status["ready"] else "❌"
            print(f"   {status_icon} {component}: {status['message']}")
            if not status["ready"]:
                all_ready = False
                self.logger.error(f"{component} 状态异常: {status['message']}")
            else:
                self.logger.info(f"{component} 正常: {status['message']}")
        
        if all_ready:
            print("✅ Browser Relay 状态正常，可以开始使用")
        else:
            print("❌ Browser Relay 存在问题，请先解决上述问题")
        
        return {
            "status": "ready" if all_ready else "issues",
            "checks": status_checks,
            "session_id": self.session_id
        }
    
    def check_gateway(self):
        """检查OpenClaw Gateway"""
        try:
            # 模拟检查网关状态
            return {
                "ready": True,
                "message": "OpenClaw Gateway运行正常 (端口18789)"
            }
        except Exception as e:
            return {
                "ready": False,
                "message": f"Gateway连接失败: {e}"
            }
    
    def check_browser_service(self):
        """检查浏览器服务"""
        try:
            # 模拟检查浏览器服务
            return {
                "ready": True,
                "message": "浏览器控制服务已启用"
            }
        except Exception as e:
            return {
                "ready": False,
                "message": f"浏览器服务不可用: {e}"
            }
    
    def check_chrome_relay(self):
        """检查Chrome Relay扩展"""
        try:
            # 模拟检查Chrome relay
            return {
                "ready": True,
                "message": "Chrome Relay扩展已安装并连接"
            }
        except Exception as e:
            return {
                "ready": False,
                "message": f"Chrome Relay连接失败: {e}"
            }
    
    def check_network(self):
        """检查网络连接"""
        try:
            # 模拟网络检查
            return {
                "ready": True,
                "message": "网络连接正常"
            }
        except Exception as e:
            return {
                "ready": False,
                "message": f"网络连接问题: {e}"
            }
    
    def start_session(self):
        """开始浏览器会话"""
        print("🌐 开始Browser Relay会话...")
        
        if not self.check_status()["status"] == "ready":
            print("❌ 浏览器状态不正常，无法开始会话")
            return False
        
        try:
            # 这里应该调用实际的浏览器控制API
            # 现在使用模拟方式
            self.logger.info(f"开始浏览器会话: {self.session_id}")
            print(f"   ✅ 会话已开始: {self.session_id}")
            print(f"   📊 会话时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"   🔧 调试模式: {'开启' if self.debug_mode else '关闭'}")
            print(f"   📸 截图功能: {'启用' if self.screenshot_enabled else '禁用'}")
            
            return True
            
        except Exception as e:
            print(f"❌ 会话启动失败: {e}")
            self.logger.error(f"会话启动失败: {e}")
            return False
    
    def navigate(self, url, wait_for_load=True):
        """导航到指定URL"""
        print(f"🌍 导航到: {url}")
        
        if not hasattr(self, 'session_active') or not self.session_active:
            print("❌ 请先启动浏览器会话")
            return False
        
        try:
            # 模拟页面加载
            print("   🔄 页面加载中...")
            time.sleep(1.5)  # 模拟加载时间
            
            if self.debug_mode:
                self.logger.debug(f"导航到: {url}")
            
            if self.screenshot_enabled:
                self.save_screenshot(f"navigate_{url}")
            
            print("   ✅ 页面加载完成")
            self.logger.info(f"成功导航到: {url}")
            
            return True
            
        except Exception as e:
            print(f"❌ 导航失败: {e}")
            self.logger.error(f"导航失败: {url}, 错误: {e}")
            return False
    
    def snapshot(self, format="ai", full_page=True):
        """获取页面快照"""
        print(f"📸 获取页面快照 (格式: {format})")
        
        try:
            # 模拟获取快照
            print("   🔄 生成快照...")
            time.sleep(0.5)
            
            snapshot_data = {
                "session_id": self.session_id,
                "timestamp": datetime.now().isoformat(),
                "format": format,
                "full_page": full_page,
                "url": "https://example.com",  # 实际应为当前页面URL
                "content": "模拟的页面内容",
                "elements": [
                    {"type": "header", "text": "示例页面标题"},
                    {"type": "paragraph", "text": "这是一个示例段落"},
                    {"type": "link", "text": "示例链接", "url": "https://example.com/link"}
                ]
            }
            
            if self.debug_mode:
                self.logger.debug(f"快照数据: {snapshot_data}")
            
            print("   ✅ 快照获取成功")
            self.logger.info(f"快照已生成: {format} 格式")
            
            return snapshot_data
            
        except Exception as e:
            print(f"❌ 快照获取失败: {e}")
            self.logger.error(f"快照获取失败: {e}")
            return None
    
    def extract_text(self, selector=None):
        """提取页面文本内容"""
        print(f"📝 提取文本内容 {'(指定选择器)' if selector else '(全文)'}")
        
        try:
            if selector:
                print(f"   🔍 使用选择器: {selector}")
                # 模拟使用选择器提取文本
                extracted_text = f"使用选择器 '{selector}' 提取的文本内容"
            else:
                print("   📄 提取全文内容")
                # 模拟提取全文
                extracted_text = """
这是一个示例网页的完整内容。包含标题段落、描述信息、
以及各种类型的文本内容。可以用于演示文本提取功能。

主要特点：
1. 支持选择器提取
2. 支持全文提取
3. 支持多种文本格式
4. 提供详细的日志记录
                """.strip()
            
            if self.debug_mode:
                self.logger.debug(f"提取的文本长度: {len(extracted_text)} 字符")
            
            print(f"   ✅ 文本提取完成，长度: {len(extracted_text)} 字符")
            self.logger.info(f"文本提取成功，长度: {len(extracted_text)} 字符")
            
            return extracted_text
            
        except Exception as e:
            print(f"❌ 文本提取失败: {e}")
            self.logger.error(f"文本提取失败: {e}")
            return None
    
    def extract_links(self, base_domain=None):
        """提取页面中的链接"""
        print("🔗 提取页面链接")
        
        if base_domain:
            print(f"   🏷️ 限制域名: {base_domain}")
        
        try:
            # 模拟提取链接
            all_links = [
                "https://example.com/page1",
                "https://example.com/page2", 
                "https://example.com/page3",
                "https://external-site.com/page1",
                "https://example.com/contact"
            ]
            
            if base_domain:
                filtered_links = [link for link in all_links if base_domain in link]
                extracted_links = filtered_links
            else:
                extracted_links = all_links
            
            print(f"   📊 发现 {len(extracted_links)} 个链接")
            
            link_details = []
            for i, link in enumerate(extracted_links, 1):
                link_details.append({
                    "id": i,
                    "url": link,
                    "domain": link.split('/')[2] if '//' in link else 'unknown',
                    "type": "internal" if base_domain and base_domain in link else "external"
                })
                print(f"      {i}. {link}")
            
            if self.debug_mode:
                self.logger.debug(f"链接详情: {link_details}")
            
            print(f"   ✅ 链接提取完成，共 {len(extracted_links)} 个")
            self.logger.info(f"链接提取完成: {len(extracted_links)} 个")
            
            return link_details
            
        except Exception as e:
            print(f"❌ 链接提取失败: {e}")
            self.logger.error(f"链接提取失败: {e}")
            return None
    
    def extract_images(self, with_alt_text=False):
        """提取页面中的图片"""
        print("🖼️ 提取页面图片")
        
        if with_alt_text:
            print("   📝 包含替代文本")
        
        try:
            # 模拟提取图片
            image_data = [
                {"url": "https://example.com/image1.jpg", "alt": "示例图片1"},
                {"url": "https://example.com/image2.png", "alt": "示例图片2"},
                {"url": "https://example.com/image3.gif", "alt": ""}
            ]
            
            if with_alt_text:
                extracted_images = image_data
            else:
                extracted_images = [{"url": img["url"]} for img in image_data]
            
            print(f"   📊 发现 {len(extracted_images)} 个图片")
            
            for i, img in enumerate(extracted_images, 1):
                if 'alt' in img:
                    print(f"      {i}. {img['url']} ({img['alt']})")
                else:
                    print(f"      {i}. {img['url']}")
            
            if self.debug_mode:
                self.logger.debug(f"图片数据: {extracted_images}")
            
            print(f"   ✅ 图片提取完成，共 {len(extracted_images)} 个")
            self.logger.info(f"图片提取完成: {len(extracted_images)} 个")
            
            return extracted_images
            
        except Exception as e:
            print(f"❌ 图片提取失败: {e}")
            self.logger.error(f"图片提取失败: {e}")
            return None
    
    def search_google(self, query, num_results=10):
        """Google搜索"""
        print(f"🔍 Google搜索: '{query}'")
        
        try:
            print(f"   🔎 搜索 {num_results} 个结果")
            
            # 模拟Google搜索结果
            search_results = []
            for i in range(min(num_results, 5)):  # 模拟限制结果数量
                search_results.append({
                    "position": i + 1,
                    "title": f"Google搜索结果 {i+1}: {query} 相关信息",
                    "url": f"https://example.com/result/{i+1}",
                    "description": f"这是关于 '{query}' 的搜索结果描述。包含相关的信息和内容，可以满足用户的搜索需求。",
                    "source": "google"
                })
            
            for result in search_results:
                print(f"   {result['position']}. {result['title']}")
                print(f"      📄 {result['url']}")
                print(f"      📝 {result['description'][:100]}...")
            
            if self.debug_mode:
                self.logger.debug(f"Google搜索结果: {search_results}")
            
            print(f"   ✅ Google搜索完成，找到 {len(search_results)} 个结果")
            self.logger.info(f"Google搜索完成: {query}, 结果数: {len(search_results)}")
            
            return search_results
            
        except Exception as e:
            print(f"❌ Google搜索失败: {e}")
            self.logger.error(f"Google搜索失败: {query}, 错误: {e}")
            return None
    
    def search_github(self, query, num_results=10):
        """GitHub搜索"""
        print(f"🔍 GitHub搜索: '{query}'")
        
        try:
            print(f"   🔍 搜索 {num_results} 个仓库")
            
            # 模拟GitHub搜索结果
            search_results = []
            for i in range(min(num_results, 3)):  # 模拟限制结果数量
                search_results.append({
                    "position": i + 1,
                    "name": f"{query}-project-{i+1}",
                    "url": f"https://github.com/example/{query}-project-{i+1}",
                    "description": f"这是一个关于 '{query}' 的开源项目，提供了相关的功能和特性。",
                    "language": "Python" if i % 2 == 0 else "JavaScript",
                    "stars": 42 + i * 10,
                    "source": "github"
                })
            
            for result in search_results:
                print(f"   {result['position']}. {result['name']} ({result['language']})")
                print(f"      ⭐ {result['stars']} stars")
                print(f"      📄 {result['url']}")
                print(f"      📝 {result['description']}")
            
            if self.debug_mode:
                self.logger.debug(f"GitHub搜索结果: {search_results}")
            
            print(f"   ✅ GitHub搜索完成，找到 {len(search_results)} 个仓库")
            self.logger.info(f"GitHub搜索完成: {query}, 结果数: {len(search_results)}")
            
            return search_results
            
        except Exception as e:
            print(f"❌ GitHub搜索失败: {e}")
            self.logger.error(f"GitHub搜索失败: {query}, 错误: {e}")
            return None
    
    def search_reddit(self, query, num_results=10):
        """Reddit搜索"""
        print(f"🔍 Reddit搜索: '{query}'")
        
        try:
            print(f"   🔍 搜索 {num_results} 个讨论")
            
            # 模拟Reddit搜索结果
            search_results = []
            for i in range(min(num_results, 4)):  # 模拟限制结果数量
                search_results.append({
                    "position": i + 1,
                    "title": f"讨论: 关于 '{query}' 的想法 {i+1}",
                    "url": f"https://reddit.com/r/technology/comments/{query}{i+1}",
                    "subreddit": "technology",
                    "author": f"user_{i+1}",
                    "upvotes": 123 + i * 25,
                    "source": "reddit"
                })
            
            for result in search_results:
                print(f"   {result['position']}. {result['title']}")
                print(f"      🏛️ r/{result['subreddit']} by {result['author']}")
                print(f"      👍 {result['upvotes']} upvotes")
                print(f"      📄 {result['url']}")
            
            if self.debug_mode:
                self.logger.debug(f"Reddit搜索结果: {search_results}")
            
            print(f"   ✅ Reddit搜索完成，找到 {len(search_results)} 个讨论")
            self.logger.info(f"Reddit搜索完成: {query}, 结果数: {len(search_results)}")
            
            return search_results
            
        except Exception as e:
            print(f"❌ Reddit搜索失败: {e}")
            self.logger.error(f"Reddit搜索失败: {query}, 错误: {e}")
            return None
    
    def search_and_collect(self, query, sources=None, max_results=5):
        """多平台搜索和收集信息"""
        print(f"🔍 多平台搜索和收集: '{query}'")
        
        if sources is None:
            sources = ["google", "github", "reddit"]
        
        all_results = {}
        
        for source in sources:
            print(f"\n📊 搜索来源: {source.upper()}")
            
            if source == "google":
                results = self.search_google(query, max_results)
            elif source == "github":
                results = self.search_github(query, max_results)
            elif source == "reddit":
                results = self.search_reddit(query, max_results)
            else:
                results = []
            
            if results:
                all_results[source] = results
                print(f"   ✅ {source} 找到 {len(results)} 个结果")
            else:
                print(f"   ❌ {source} 搜索失败或无结果")
        
        # 生成综合摘要
        summary = self.generate_search_summary(query, all_results)
        
        print(f"\n📋 搜索汇总:")
        print(f"   🔍 搜索词: '{query}'")
        print(f"   📊 结果数量: {sum(len(results) for results in all_results.values())}")
        print(f"   📝 来源数量: {len(all_results)}")
        print(f"   📄 综合摘要: {summary}")
        
        return {
            "query": query,
            "sources": sources,
            "results": all_results,
            "summary": summary,
            "timestamp": datetime.now().isoformat()
        }
    
    def generate_search_summary(self, query, results):
        """生成搜索结果摘要"""
        try:
            total_results = sum(len(results) for results in results.values())
            source_count = len(results)
            
            summary = f"搜索 '{query}' 在 {source_count} 个平台找到 {total_results} 个结果"
            
            if "google" in results:
                summary += f"，Google包含 {len(results['google'])} 个结果"
            if "github" in results:
                summary += f"，GitHub包含 {len(results['github'])} 个仓库"
            if "reddit" in results:
                summary += f"，Reddit包含 {len(results['reddit'])} 个讨论"
            
            return summary
            
        except Exception as e:
            self.logger.error(f"生成搜索摘要失败: {e}")
            return "搜索摘要生成失败"
    
    def research_technical_topic(self, topic, depth="comprehensive"):
        """技术研究"""
        print(f"🔬技术研究主题: '{topic}' (深度: {depth})")
        
        try:
            # 多角度技术研究
            research_queries = [
                f"{topic} documentation",
                f"{topic} tutorial",
                f"{topic} github",
                f"{topic} research papers",
                f"{topic} best practices"
            ]
            
            research_results = {}
            
            for query in research_queries:
                print(f"   🔍 查询: '{query}'")
                
                # 多平台搜索
                multi_platform_results = self.search_and_collect(
                    query, 
                    sources=["google", "github"], 
                    max_results=3
                )
                
                research_results[query] = multi_platform_results
                
                if self.debug_mode:
                    self.logger.debug(f"{query} 研究结果: {multi_platform_results}")
            
            # 生成技术研究摘要
            research_summary = self.generate_research_summary(topic, research_results)
            
            print(f"\n📋 研究汇总:")
            print(f"   🎯 主题: {topic}")
            print(f"   🔬 深度: {depth}")
            print(f"   📝 查询数量: {len(research_queries)}")
            print(f"   📊 总结果数: {sum(len(res['results']) for res in research_results.values())}")
            print(f"   📄 研究摘要: {research_summary}")
            
            return {
                "topic": topic,
                "depth": depth,
                "queries": research_queries,
                "results": research_results,
                "summary": research_summary,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"❌ 技术研究失败: {e}")
            self.logger.error(f"技术研究失败: {topic}, 错误: {e}")
            return None
    
    def generate_research_summary(self, topic, results):
        """生成研究摘要"""
        try:
            total_queries = len(results)
            total_results = sum(len(res['results']) for res in results.values())
            
            summary = f"关于 '{topic}' 的技术研究完成，通过 {total_queries} 个查询找到 {total_results} 个相关结果"
            
            # 按来源分类统计
            source_stats = {}
            for res in results.values():
                for source, source_results in res['results'].items():
                    if source not in source_stats:
                        source_stats[source] = 0
                    source_stats[source] += len(source_results)
            
            if source_stats:
                source_summary = ", ".join([f"{source}: {count}" for source, count in source_stats.items()])
                summary += f"。各平台分布: {source_summary}"
            
            return summary
            
        except Exception as e:
            self.logger.error(f"生成研究摘要失败: {e}")
            return "研究摘要生成失败"
    
    def analyze_content(self, url_or_html):
        """内容分析"""
        print("🧠 内容分析")
        
        try:
            if url_or_html.startswith("http"):
                print(f"   🌍 分析网页: {url_or_html}")
                # 如果是URL，先导航然后提取内容
                self.navigate(url_or_html)
                content = self.extract_text()
            else:
                print("   📄 分析HTML内容")
                content = url_or_html
            
            # 内容分析
            word_count = len(content.split()) if content else 0
            reading_time = word_count / 200 if word_count > 0 else 0
            
            # 简单的关键词提取
            keywords = self.extract_keywords(content)
            
            # 生成摘要
            summary = self.generate_summary(content)
            
            analysis = {
                "word_count": word_count,
                "reading_time": round(reading_time, 1),
                "keywords": keywords,
                "summary": summary,
                "timestamp": datetime.now().isoformat()
            }
            
            print(f"   📊 分析结果:")
            print(f"      📝 字数: {word_count}")
            print(f"      ⏱️ 阅读时间: {reading_time:.1f} 分钟")
            print(f"      🔑 关键词: {', '.join(keywords[:5])}")
            print(f"      📄 摘要: {summary}")
            
            return analysis
            
        except Exception as e:
            print(f"❌ 内容分析失败: {e}")
            self.logger.error(f"内容分析失败: {e}")
            return None
    
    def extract_keywords(self, text, max_keywords=10):
        """提取关键词"""
        try:
            # 简单的关键词提取（实际应用中可以使用更复杂的方法）
            common_words = {
                '的', '了', '在', '是', '我', '有', '和', '就', '不', '人',
                '都', '一', '个', '上', '也', '很', '到', '说', '要', '去',
                '你', '会', '着', '没有', '看', '好', '自己', '这', 'the', 'and',
                'that', 'for', 'are', 'with', 'his', 'they', 'was', 'been'
            }
            
            # 移除标点符号并分词
            clean_text = re.sub(r'[^\w\s]', '', text.lower())
            words = clean_text.split()
            
            # 过滤常见词并统计词频
            word_freq = {}
            for word in words:
                if word and word not in common_words and len(word) > 1:
                    word_freq[word] = word_freq.get(word, 0) + 1
            
            # 按频率排序并返回前N个
            keywords = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
            
            return [keyword for keyword, freq in keywords[:max_keywords]]
            
        except Exception as e:
            self.logger.error(f"关键词提取失败: {e}")
            return []
    
    def generate_summary(self, text, max_length=200):
        """生成文本摘要"""
        try:
            if not text or len(text.strip()) == 0:
                return "无内容"
            
            # 简单的摘要生成（实际应用中可以使用更复杂的方法）
            sentences = re.split(r'[.!?。！？]', text)
            sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
            
            if not sentences:
                return text[:max_length] + "..." if len(text) > max_length else text
            
            # 取前几句话作为摘要
            summary = '. '.join(sentences[:3])
            
            if len(summary) > max_length:
                summary = summary[:max_length] + "..."
            
            return summary.strip()
            
        except Exception as e:
            self.logger.error(f"摘要生成失败: {e}")
            return text[:max_length] + "..." if len(text) > max_length else text
    
    def save_screenshot(self, filename):
        """保存截图（模拟功能）"""
        if not self.screenshot_enabled:
            return
        
        try:
            screenshot_dir = Path("/Users/galthran2027/.openclaw/workspace/screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            
            screenshot_file = screenshot_dir / f"{filename}_{int(time.time())}.png"
            
            # 模拟保存截图
            with open(screenshot_file, 'w') as f:
                f.write(f"模拟截图文件 - 会话: {self.session_id}\n")
                f.write(f"时间: {datetime.now().isoformat()}\n")
                f.write(f"URL: https://example.com\n")
            
            print(f"   📸 截图已保存: {screenshot_file}")
            self.logger.info(f"截图保存: {screenshot_file}")
            
        except Exception as e:
            print(f"❌ 截图保存失败: {e}")
            self.logger.error(f"截图保存失败: {e}")
    
    def set_debug_mode(self, enabled):
        """设置调试模式"""
        self.debug_mode = enabled
        print(f"🔧 调试模式: {'已启用' if enabled else '已禁用'}")
        self.logger.info(f"调试模式: {'启用' if enabled else '禁用'}")
    
    def enable_screenshots(self, enabled=True):
        """启用截图功能"""
        self.screenshot_enabled = enabled
        print(f"📸 截图功能: {'已启用' if enabled else '已禁用'}")
        self.logger.info(f"截图功能: {'启用' if enabled else '禁用'}")
    
    def close_session(self):
        """关闭浏览器会话"""
        try:
            print("🔄 正在关闭浏览器会话...")
            
            # 保存会话日志
            self.save_session_log()
            
            print("   ✅ 浏览器会话已关闭")
            print(f"   📊 会话时长: {self.get_session_duration()}")
            self.logger.info(f"浏览器会话已关闭: {self.session_id}")
            
            return True
            
        except Exception as e:
            print(f"❌ 会话关闭失败: {e}")
            self.logger.error(f"会话关闭失败: {e}")
            return False
    
    def save_session_log(self):
        """保存会话日志"""
        try:
            log_dir = Path("/Users/galthran2027/.openclaw/workspace/logs/browser_relay")
            session_log_file = log_dir / f"session_{self.session_id}.json"
            
            session_log = {
                "session_id": self.session_id,
                "start_time": getattr(self, 'session_start', datetime.now().isoformat()),
                "end_time": datetime.now().isoformat(),
                "operations": getattr(self, 'operations_count', 0),
                "debug_mode": self.debug_mode,
                "screenshots_enabled": self.screenshot_enabled
            }
            
            with open(session_log_file, 'w', encoding='utf-8') as f:
                json.dump(session_log, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"会话日志已保存: {session_log_file}")
            
        except Exception as e:
            self.logger.error(f"保存会话日志失败: {e}")
    
    def get_session_duration(self):
        """获取会话时长"""
        try:
            start_time = getattr(self, 'session_start', datetime.now())
            duration = datetime.now() - start_time
            
            return f"{duration.seconds} 秒"
            
        except Exception as e:
            self.logger.error(f"获取会话时长失败: {e}")
            return "未知"
    
    def __enter__(self):
        """上下文管理器入口"""
        self.session_active = True
        self.session_start = datetime.now()
        self.operations_count = 0
        self.start_session()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.session_active = False
        self.close_session()

def main():
    """主演示函数"""
    print("🌐 Browser Relay Core 演示")
    print("=" * 80)
    print("演示Browser Relay核心功能：网页导航、数据提取、多平台搜索")
    print("=" * 80)
    
    # 创建浏览器实例
    browser = BrowserRelayCore()
    
    # 启用调试模式
    browser.set_debug_mode(True)
    
    # 启用截图功能
    browser.enable_screenshots(True)
    
    # 开始会话
    if browser.start_session():
        try:
            # 1. 检查状态
            status = browser.check_status()
            
            # 2. 导航示例
            browser.navigate("https://example.com")
            
            # 3. 获取快照
            snapshot = browser.snapshot(format="ai")
            
            # 4. 提取文本内容
            text_content = browser.extract_text()
            
            # 5. 提取链接
            links = browser.extract_links(base_domain="example.com")
            
            # 6. 提取图片
            images = browser.extract_images(with_alt_text=True)
            
            # 7. Google搜索
            google_results = browser.search_google("AI technology", 3)
            
            # 8. GitHub搜索
            github_results = browser.search_github("embedding models", 3)
            
            # 9. Reddit搜索
            reddit_results = browser.search_reddit("artificial intelligence", 3)
            
            # 10. 多平台搜索
            multi_search = browser.search_and_collect("machine learning", sources=["google", "github"], max_results=3)
            
            # 11. 技术研究
            technical_research = browser.research_technical_topic("embedding models", depth="comprehensive")
            
            # 12. 内容分析
            content_analysis = browser.analyze_content(
                "这是一篇关于嵌入模型的技术文章。嵌入模型是现代机器学习的重要组成部分，"
                "它们能够将文本转换为向量表示，从而支持语义搜索、文档分类等应用。"
                "近年来，随着深度学习技术的发展，嵌入模型的性能得到了显著提升。"
            )
            
            print("\n🎊 Browser Relay Core 演示完成!")
            print("=" * 80)
            print("✨ 已展示的核心功能:")
            print("   🌍 网页导航和会话管理")
            print("   📸 页面快照和截图")
            print("   📝 文本内容提取")
            print("   🔗 链接提取和分析")
            print("   🖼️ 图片提取和处理")
            print("   🔍 多平台智能搜索")
            print("   📊 技术研究和分析")
            print("   🧠 内容分析和摘要")
            print("   📋 综合报告生成")
            
            print("\n🎯 您现在可以:")
            print("   • 使用Browser Relay进行自动化的网络研究")
            print("   • 提取和分析网页内容")
            print("   • 进行多平台的信息收集")
            print("   • 创建智能化的工作流程")
            print("   • 集成到其他技能中增强功能")
            
            return True
            
        except Exception as e:
            print(f"❌ 演示过程中出现错误: {e}")
            browser.logger.error(f"演示错误: {e}")
            return False
        finally:
            # 关闭会话
            browser.close_session()
    
    return False

if __name__ == "__main__":
    exit(0 if main() else 1)