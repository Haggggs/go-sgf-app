#!/usr/bin/env python3
"""
A股情绪数据采集器 - 简易版
直接解析雪球页面内容

作者: Devi
日期: 2026-03-07
"""

import json
import re
from datetime import datetime
from pathlib import Path

# 配置
DATA_DIR = Path("~/.openclaw/workspace/knowledge/情绪数据")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def parse_xueqiu_html(html_content: str) -> dict:
    """解析雪球HTML内容"""
    
    data = {
        "timestamp": datetime.now().isoformat(),
        "market": {
            "sh": {"value": 0, "change": "0%"},
            "sz": {"value": 0, "change": "0%"},
            "cyb": {"value": 0, "change": "0%"}
        },
        "topics": [],
        "hot_stocks": [],
    }
    
    # 提取市场数据
    # 上证指数
    sh_match = re.search(r'上证指数.*?(\d+\.\d+).*?([+-]?\d+\.?\d*)%', html_content)
    if sh_match:
        data["market"]["sh"]["value"] = float(sh_match.group(1))
        data["market"]["sh"]["change"] = sh_match.group(2) + "%"
    
    # 深证成指
    sz_match = re.search(r'深证成指.*?(\d+\.\d+).*?([+-]?\d+\.?\d*)%', html_content)
    if sz_match:
        data["market"]["sz"]["value"] = float(sz_match.group(1))
        data["market"]["sz"]["change"] = sz_match.group(2) + "%"
    
    # 创业板指
    cyb_match = re.search(r'创业板指.*?(\d+\.\d+).*?([+-]?\d+\.?\d*)%', html_content)
    if cyb_match:
        data["market"]["cyb"]["value"] = float(cyb_match.group(1))
        data["market"]["cyb"]["change"] = cyb_match.group(2) + "%"
    
    # 提取热门话题
    topic_pattern = re.findall(r'\d+\s+([^\n]+?)(?=\d+\s+\w|$)', html_content)
    topics = []
    for t in topic_pattern[:10]:
        t = t.strip()
        if len(t) > 5 and len(t) < 50:
            topics.append(t)
    data["topics"] = topics
    
    # 提取热股
    stock_pattern = re.findall(r'([^\n]+?)\s+([+-]?\d+\.\d+)%', html_content)
    stocks = []
    for name, change in stock_pattern[:10]:
        name = name.strip()
        if name and len(name) < 20:
            stocks.append({"name": name, "change": change + "%"})
    data["hot_stocks"] = stocks
    
    return data


def save_data(data: dict):
    """保存数据"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    # 保存为JSON
    json_file = DATA_DIR / f"{today}_情绪数据.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    # 生成Markdown报告
    md_file = DATA_DIR / f"{today}_情绪报告.md"
    report = generate_report(data)
    with open(md_file, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"✅ 已保存:")
    print(f"   - {json_file}")
    print(f"   - {md_file}")
    
    return json_file, md_file


def generate_report(data: dict) -> str:
    """生成Markdown报告"""
    
    topics = data.get("topics", [])
    stocks = data.get("hot_stocks", [])
    market = data.get("market", {})
    
    report = f"""# A股情绪数据日报

**生成时间**: {data['timestamp']}

---

## 📊 市场行情

| 指数 | 点位 | 涨跌 |
|------|------|------|
| 上证指数 | {market['sh']['value']} | {market['sh']['change']} |
| 深证成指 | {market['sz']['value']} | {market['sz']['change']} |
| 创业板指 | {market['cyb']['value']} | {market['cyb']['change']} |

---

## 🔥 热门话题

"""
    
    for i, topic in enumerate(topics, 1):
        report += f"{i}. {topic}\n"
    
    report += "\n## 📈 热股榜\n\n"
    report += "| # | 股票 | 涨跌 |\n|---|---|---|\n"
    
    for i, stock in enumerate(stocks, 1):
        report += f"| {i} | {stock['name']} | {stock['change']} |\n"
    
    report += """
---

*数据来源: 雪球*
*采集时间: """ + data['timestamp'] + """*
"""
    
    return report


def calculate_sentiment_score(data: dict) -> dict:
    """计算情绪得分"""
    
    # 1. 市场涨跌得分 (40%)
    market = data.get("market", {})
    sh_change = float(market.get("sh", {}).get("change", "0").replace("%", ""))
    sz_change = float(market.get("sz", {}).get("change", "0").replace("%", ""))
    avg_change = (sh_change + sz_change) / 2
    
    # 涨幅 > 1% 得40分, 0% 得20分, < -1% 得0分
    market_score = max(0, min(40, 20 + avg_change * 20))
    
    # 2. 热股得分 (30%)
    stocks = data.get("hot_stocks", [])
    if stocks:
        total_change = sum(float(s["change"].replace("%", "")) for s in stocks)
        avg_stock_change = total_change / len(stocks)
        # 平均涨幅 > 5% 得30分, 0% 得15分, < -5% 得0分
        stock_score = max(0, min(30, 15 + avg_stock_change * 3))
    else:
        stock_score = 15
    
    # 3. 话题得分 (30%)
    topics = data.get("topics", [])
    # 话题数量越多说明市场越活跃
    topic_score = min(30, len(topics) * 3)
    
    # 总分
    total = market_score + stock_score + topic_score
    
    # 情绪等级
    if total >= 80:
        sentiment = "极度乐观"
    elif total >= 60:
        sentiment = "乐观"
    elif total >= 40:
        sentiment = "中性"
    elif total >= 20:
        sentiment = "悲观"
    else:
        sentiment = "极度恐慌"
    
    return {
        "score": round(total),
        "sentiment": sentiment,
        "details": {
            "market_score": round(market_score),
            "stock_score": round(stock_score),
            "topic_score": round(topic_score),
        }
    }


if __name__ == "__main__":
    print("🎯 A股情绪数据采集器")
    print(f"数据目录: {DATA_DIR}")
    
    # 示例: 解析已保存的HTML
    print("\n请通过浏览器采集数据后保存HTML文件")
    print("然后使用 parse_xueqiu_html() 函数解析")
