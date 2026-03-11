#!/usr/bin/env python3
"""
雪球数据采集器 - Xueqiu Data Collector
使用浏览器自动化获取雪球热门数据

作者: Devi
日期: 2026-03-07
"""

import json
import re
import time
from datetime import datetime
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False
    print("⚠️ Playwright not installed. Run: pip install playwright && playwright install chromium")

# 配置
DATA_DIR = Path("~/.openclaw/workspace/knowledge/情绪数据").expanduser()
DATA_DIR.mkdir(parents=True, exist_ok=True)

XUEQIU_URL = "https://xueqiu.com/"


def collect_xueqiu_data():
    """采集雪球数据"""
    if not PLAYWRIGHT_AVAILABLE:
        return None
    
    data = {
        "timestamp": datetime.now().isoformat(),
        "market": {},
        "topics": [],
        "hot_stocks": [],
    }
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            # 打开雪球首页
            print("📡 正在打开雪球...")
            page.goto(XUEQIU_URL, timeout=30000)
            time.sleep(5)
            
            # 获取页面内容
            content = page.content()
            
            # 提取热门话题
            topics = extract_topics(page)
            data["topics"] = topics
            print(f"✅ 获取到 {len(topics)} 个热门话题")
            
            # 提取热股榜
            hot_stocks = extract_hot_stocks(page)
            data["hot_stocks"] = hot_stocks
            print(f"✅ 获取到 {len(hot_stocks)} 只热股")
            
            # 提取市场数据
            market = extract_market(page)
            data["market"] = market
            print(f"✅ 获取到市场数据")
            
        except Exception as e:
            print(f"❌ 采集失败: {e}")
        finally:
            browser.close()
    
    return data


def extract_topics(page) -> list:
    """提取热门话题"""
    topics = []
    
    try:
        # 尝试查找热门话题区域
        topic_elements = page.query_selector_all("//div[contains(@class, 'topic')]//a")
        
        for elem in topic_elements[:15]:
            try:
                text = elem.inner_text().strip()
                if text and len(text) > 5:
                    topics.append(text)
            except:
                continue
                
    except Exception as e:
        print(f"⚠️ 话题提取失败: {e}")
    
    return topics


def extract_hot_stocks(page) -> list:
    """提取热股榜"""
    stocks = []
    
    try:
        # 查找热股榜元素
        stock_elements = page.query_selector_all("//div[contains(@class, 'stock')]//a")
        
        for elem in stock_elements[:15]:
            try:
                text = elem.inner_text().strip()
                if text and len(text) > 0:
                    stocks.append(text)
            except:
                continue
                
    except Exception as e:
        print(f"⚠️ 热股提取失败: {e}")
    
    return stocks


def extract_market(page) -> dict:
    """提取市场数据"""
    market = {
        "sh": {},
        "sz": {},
        "cyb": {},
    }
    
    try:
        # 提取指数数据
        index_text = page.inner_text("//div[contains(@class, 'index')]")
        
        # 尝试匹配上证、深证、创业板
        sh_match = re.search(r'上证.*?([+-]?\d+\.?\d*)%?', index_text or "")
        sz_match = re.search(r'深证.*?([+-]?\d+\.?\d*)%?', index_text or "")
        
        if sh_match:
            market["sh"]["change"] = sh_match.group(1)
        if sz_match:
            market["sz"]["change"] = sz_match.group(1)
            
    except Exception as e:
        print(f"⚠️ 市场数据提取失败: {e}")
    
    return market


def save_data(data: dict):
    """保存数据"""
    if not data:
        print("❌ 无数据可保存")
        return
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    # 保存原始数据
    raw_file = DATA_DIR / f"{today}_xueqiu_raw.json"
    with open(raw_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ 已保存: {raw_file}")
    
    return raw_file


def main():
    print("=" * 50)
    print("🎯 雪球数据采集器")
    print("=" * 50)
    
    data = collect_xueqiu_data()
    
    if data:
        save_data(data)
        print("\n📊 采集完成!")
        print(f"话题数: {len(data.get('topics', []))}")
        print(f"热股数: {len(data.get('hot_stocks', []))}")
    else:
        print("❌ 采集失败")


if __name__ == "__main__":
    main()
