#!/usr/bin/env python3
"""
A股情绪指数采集系统
A股 Sentiment Index Collection System

数据源:
1. 雪球热门话题 - 舆论焦点
2. 雪球热股榜 - 资金关注
3. 市场技术面 - 涨跌停/资金流向

作者: Devi
日期: 2026-03-07
"""

import json
import os
from datetime import datetime
from pathlib import Path

# 配置
DATA_DIR = Path("~/.openclaw/workspace/knowledge/情绪数据").expanduser()
CONFIG = {
    "data_dir": DATA_DIR,
    "xueqiu_url": "https://xueqiu.com/",
    "report_time": "18:00",  # 每天报告时间
}

# 确保目录存在
DATA_DIR.mkdir(parents=True, exist_ok=True)


def save_data(data_type: str, data: dict):
    """保存数据到文件"""
    today = datetime.now().strftime("%Y-%m-%d")
    file_path = DATA_DIR / f"{today}_{data_type}.json"
    
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 已保存: {file_path}")
    return file_path


def load_history(days: int = 7):
    """加载历史数据"""
    history = []
    today = datetime.now()
    
    for i in range(days):
        date = today.replace(day=today.day - i)
        date_str = date.strftime("%Y-%m-%d")
        
        for data_type in ["topics", "hot_stocks", "sentiment"]:
            file_path = DATA_DIR / f"{date_str}_{data_type}.json"
            if file_path.exists():
                with open(file_path, encoding="utf-8") as f:
                    history.append(json.load(f))
    
    return history


def calculate_sentiment_index(topics_data: dict, hot_stocks_data: dict) -> dict:
    """
    计算综合情绪指数
    
    权重分配:
    - 话题热度: 30%
    - 热股涨跌: 25%
    - 资金流向: 25%
    - 技术面: 20%
    """
    
    # 1. 话题热度得分 (0-100)
    topic_score = 50  # 默认中性
    
    # 2. 热股涨跌得分
    stock_score = 50
    
    # 3. 资金流向得分
    flow_score = 50
    
    # 4. 技术面得分
    tech_score = 50
    
    # 综合得分
    total_score = (
        topic_score * 0.30 +
        stock_score * 0.25 +
        flow_score * 0.25 +
        tech_score * 0.20
    )
    
    # 情绪等级
    if total_score >= 70:
        sentiment = "极度乐观"
    elif total_score >= 60:
        sentiment = "乐观"
    elif total_score >= 40:
        sentiment = "中性"
    elif total_score >= 30:
        sentiment = "悲观"
    else:
        sentiment = "极度悲观"
    
    return {
        "timestamp": datetime.now().isoformat(),
        "score": round(total_score, 2),
        "sentiment": sentiment,
        "components": {
            "topic_score": topic_score,
            "stock_score": stock_score,
            "flow_score": flow_score,
            "tech_score": tech_score,
        },
        "interpretation": get_interpretation(total_score)
    }


def get_interpretation(score: float) -> str:
    """获取情绪解读"""
    interpretations = {
        "极度乐观": "市场情绪过热，可能存在泡沫风险，建议谨慎",
        "乐观": "市场情绪良好，可以适度参与",
        "中性": "市场情绪平稳，建议观望",
        "悲观": "市场情绪低迷，可能存在机会",
        "极度悲观": "市场恐慌，可能出现反弹机会",
    }
    return interpretations.get(score, "未知")


def generate_daily_report(topics: list, hot_stocks: list, sentiment: dict) -> str:
    """生成每日报告"""
    report = f"""# A股情绪指数日报
生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## 情绪概览

| 指标 | 数值 |
|------|------|
| 情绪得分 | {sentiment['score']} |
| 情绪等级 | {sentiment['sentiment']} |
| 解读 | {sentiment['interpretation']} |

## 热门话题

"""
    
    for i, topic in enumerate(topics[:10], 1):
        report += f"{i}. {topic}\n"
    
    report += """
## 热股榜

"""
    
    for i, stock in enumerate(hot_stocks[:10], 1):
        report += f"{i}. {stock}\n"
    
    report += """
---
*数据来源: 雪球*
"""
    
    return report


if __name__ == "__main__":
    print("🎯 A股情绪指数采集系统")
    print(f"数据目录: {DATA_DIR}")
    print("初始化完成!")
