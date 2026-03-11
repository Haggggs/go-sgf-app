#!/usr/bin/env python3
"""
ASEI 情绪指数计算器 v1.1
基于 A股综合情绪指标体系 v1.0
集成 Web Search 功能 - 通过 MCP + MiniMax 获取实时数据

作者: Devi
日期: 2026-03-08
"""

import json
import re
from datetime import datetime
from pathlib import Path

# 配置
DATA_DIR = Path("~/.openclaw/workspace/knowledge/情绪数据").expanduser()
DATA_DIR.mkdir(parents=True, exist_ok=True)


# ==================== Web Search 集成 ====================
class ASEIWebSearch:
    """ASEI 专用搜索 - 通过 MCP + MiniMax"""
    
    def __init__(self):
        self.searcher = None
    
    def _get_searcher(self):
        """延迟加载搜索器"""
        if self.searcher is None:
            import sys
            sys.path.append("/Users/galthran2027/.openclaw/workspace/skills/web-search")
            from search_handler import WebSearch
            self.searcher = WebSearch()
        return self.searcher
    
    def search(self, query: str) -> dict:
        """执行搜索"""
        try:
            searcher = self._get_searcher()
            result = searcher.search(query)
            return result
        except Exception as e:
            print(f"搜索错误: {e}")
            return {}
    
    def close(self):
        """关闭连接"""
        if self.searcher:
            self.searcher.close()
    
    def fetch_market_data(self):
        """获取市场数据"""
        print("🔍 搜索实时市场数据...")
        
        data = {
            "price": {},
            "fund": {},
            "risk": {},
            "liquidity": {}
        }
        
        # 1. 价格行为数据
        print("  📊 获取涨跌停数据...")
        result = self.search("今日A股涨跌停数量 涨停板")
        data["price"]["zt_dt"] = result
        
        result = self.search("A股上涨家数 下跌家数")
        data["price"]["breadth"] = result
        
        # 2. 资金行为数据
        print("  💰 获取资金流向...")
        result = self.search("北向资金流入 今日")
        data["fund"]["northbound"] = result
        
        result = self.search("融资融券余额 今日")
        data["fund"]["margin"] = result
        
        # 3. 风险偏好数据
        print("  ⚠️ 获取市场情绪...")
        result = self.search("iVIX 中国波指 今日")
        data["risk"]["ivix"] = result
        
        result = self.search("P/C ratio 期权 A股")
        data["risk"]["pc_ratio"] = result
        
        # 4. 流动性数据
        print("  📈 获取成交量数据...")
        result = self.search("两市成交额 今日A股")
        data["liquidity"]["volume"] = result
        
        return data
    
    def extract_number(self, text: str, pattern: str) -> float:
        """从文本中提取数字"""
        try:
            match = re.search(pattern, text)
            if match:
                return float(match.group(1).replace(",", ""))
        except:
            pass
        return None


# ==================== 评分计算 ====================

def calculate_price_score(zt_count, dt_count, up_count, down_count):
    """
    计算价格行为得分 (30分)
    
    指标:
    - 涨跌家数比
    - 涨停跌停比
    """
    # 涨跌家数比 (15分)
    if up_count + down_count > 0:
        breadth = up_count / (up_count + down_count)
        breadth_score = breadth * 15
    else:
        breadth_score = 7.5
    
    # 涨停跌停比 (15分)
    if dt_count > 0:
        limit_ratio = zt_count / (zt_count + dt_count)
    else:
        limit_ratio = 0.5
    
    if limit_ratio >= 0.9:
        limit_score = 15  # 极度贪婪
    elif limit_ratio >= 0.8:
        limit_score = 12
    elif limit_ratio >= 0.6:
        limit_score = 9
    elif limit_ratio >= 0.4:
        limit_score = 6
    else:
        limit_score = 3  # 恐慌
    
    return breadth_score + limit_score


def calculate_fund_score(north_flow, margin_buy, etf_flow):
    """
    计算资金行为得分 (30分)
    
    指标:
    - 北向资金
    - 融资买入
    - ETF资金流
    """
    # 北向资金 (10分)
    if north_flow > 100:
        north_score = 10
    elif north_flow > 50:
        north_score = 8
    elif north_flow > 0:
        north_score = 5
    elif north_flow > -50:
        north_score = 2
    else:
        north_score = 0
    
    # 融资买入 (10分)
    if margin_buy > 100:
        margin_score = 10
    elif margin_buy > 50:
        margin_score = 8
    elif margin_buy > 0:
        margin_score = 5
    elif margin_buy > -50:
        margin_score = 2
    else:
        margin_score = 0
    
    # ETF资金流 (10分)
    if etf_flow > 50:
        etf_score = 10
    elif etf_flow > 20:
        etf_score = 8
    elif etf_flow > 0:
        etf_score = 5
    elif etf_flow > -20:
        etf_score = 2
    else:
        etf_score = 0
    
    return north_score + margin_score + etf_score


def calculate_risk_score(pc_ratio, ivix):
    """
    计算风险偏好得分 (20分)
    
    指标:
    - P/C比
    - iVIX
    """
    # P/C比 (10分)
    if pc_ratio < 0.5:
        pc_score = 10  # 贪婪
    elif pc_ratio < 0.8:
        pc_score = 7
    elif pc_ratio < 1.0:
        pc_score = 5
    elif pc_ratio < 1.3:
        pc_score = 3
    else:
        pc_score = 1  # 恐慌
    
    # iVIX (10分)
    if ivix < 15:
        ivix_score = 10  # 过热
    elif ivix < 20:
        ivix_score = 7
    elif ivix < 25:
        ivix_score = 5
    elif ivix < 35:
        ivix_score = 3
    else:
        ivix_score = 1  # 恐慌
    
    return pc_score + ivix_score


def calculate_liquidity_score(volume, turnover, limit_concentration):
    """
    计算流动性得分 (20分)
    
    指标:
    - 成交额
    - 换手率
    - 涨停集中度
    """
    # 成交额 (7分) - 假设历史均值1万亿
    volume_ratio = volume / 10000  # 亿
    if volume_ratio > 2:
        volume_score = 7
    elif volume_ratio > 1.5:
        volume_score = 5
    elif volume_ratio > 1:
        volume_score = 3
    else:
        volume_score = 1
    
    # 换手率 (7分)
    if turnover > 3:
        turnover_score = 7
    elif turnover > 2:
        turnover_score = 5
    elif turnover > 1:
        turnover_score = 3
    else:
        turnover_score = 1
    
    # 涨停集中度 (6分)
    if limit_concentration > 30:
        conc_score = 6
    elif limit_concentration > 20:
        conc_score = 4
    elif limit_concentration > 10:
        conc_score = 2
    else:
        conc_score = 1
    
    return volume_score + turnover_score + conc_score


# ==================== 主计算 ====================

def calculate_asei(
    zt_count=50, dt_count=10,
    up_count=3000, down_count=1500,
    north_flow=50, margin_buy=80, etf_flow=30,
    pc_ratio=0.8, ivix=20,
    volume=15000, turnover=2, limit_concentration=15
):
    """
    计算综合情绪指数
    """
    # 各模块得分
    price_score = calculate_price_score(zt_count, dt_count, up_count, down_count)
    fund_score = calculate_fund_score(north_flow, margin_buy, etf_flow)
    risk_score = calculate_risk_score(pc_ratio, ivix)
    liquid_score = calculate_liquidity_score(volume, turnover, limit_concentration)
    
    # 加权总分
    total = (
        price_score * 0.30 +
        fund_score * 0.30 +
        risk_score * 0.20 +
        liquid_score * 0.20
    )
    
    # 情绪等级
    if total >= 90:
        sentiment = "泡沫"
    elif total >= 80:
        sentiment = "过热"
    elif total >= 60:
        sentiment = "乐观"
    elif total >= 40:
        sentiment = "中性"
    elif total >= 20:
        sentiment = "恐慌"
    else:
        sentiment = "极端恐慌"
    
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "total_score": round(total, 1),
        "sentiment": sentiment,
        "components": {
            "price_score": round(price_score, 1),
            "fund_score": round(fund_score, 1),
            "risk_score": round(risk_score, 1),
            "liquid_score": round(liquid_score, 1)
        },
        "raw_data": {
            "zt_count": zt_count,
            "dt_count": dt_count,
            "up_count": up_count,
            "down_count": down_count,
            "north_flow": north_flow,
            "margin_buy": margin_buy,
            "etf_flow": etf_flow,
            "pc_ratio": pc_ratio,
            "ivix": ivix,
            "volume": volume,
            "turnover": turnover,
            "limit_concentration": limit_concentration
        }
    }


def generate_report(data, web_data=None):
    """生成报告"""
    d = data
    
    # 提取搜索结果摘要
    news_summary = ""
    if web_data:
        news_summary = "\n📰 实时新闻摘要:\n"
        for category, results in web_data.items():
            if results:
                try:
                    content = results.get("result", {}).get("content", [{}])[0].get("text", "")
                    if content:
                        # 提取前100字
                        preview = content[:200].replace("\n", " ")
                        news_summary += f"   - {category}: {preview}...\n"
                except:
                    pass
    
    return f"""
=====================================
    A股情绪指数报告 (ASEI v1.1)
    日期: {d['date']}
=====================================

🎯 综合分数: {d['total_score']}/100 ({d['sentiment']})

📊 四项检查:

1. 价格行为: {d['components']['price_score']}/30
   - 涨跌家数: 上涨{d['raw_data']['up_count']}, 下跌{d['raw_data']['down_count']}
   - 涨跌停: 涨停{d['raw_data']['zt_count']}, 跌停{d['raw_data']['dt_count']}

2. 资金行为: {d['components']['fund_score']}/30
   - 北向资金: {d['raw_data']['north_flow']}亿
   - 融资买入: {d['raw_data']['margin_buy']}亿
   - ETF净申购: {d['raw_data']['etf_flow']}亿

3. 风险偏好: {d['components']['risk_score']}/20
   - P/C比: {d['raw_data']['pc_ratio']}
   - iVIX: {d['raw_data']['ivix']}

4. 流动性: {d['components']['liquid_score']}/20
   - 成交额: {d['raw_data']['volume']}亿
   - 换手率: {d['raw_data']['turnover']}%
   - 涨停集中度: {d['raw_data']['limit_concentration']}%

{news_summary}
💡 建议: {'减仓' if d['total_score'] > 80 else '持有' if d['total_score'] > 40 else '建仓'}

=====================================
"""


def main(auto_fetch=True):
    print("=" * 50)
    print("  ASEI 情绪指数计算器 v1.1")
    print("  (集成 Web Search - MCP + MiniMax)")
    print("=" * 50)
    
    web_data = None
    
    if auto_fetch:
        # 自动获取实时数据
        web_searcher = ASEIWebSearch()
        web_data = web_searcher.fetch_market_data()
        web_searcher.close()
    
    # 示例数据 (待替换为真实采集数据)
    sample_data = calculate_asei(
        zt_count=50,      # 涨停数
        dt_count=10,      # 跌停数
        up_count=3000,    # 上涨数
        down_count=1500,  # 下跌数
        north_flow=50,    # 北向资金(亿)
        margin_buy=80,    # 融资买入(亿)
        etf_flow=30,      # ETF净申购(亿)
        pc_ratio=0.8,     # P/C比
        ivix=20,          # iVIX
        volume=15000,     # 成交额(亿)
        turnover=2,       # 换手率(%)
        limit_concentration=15  # 涨停集中度(%)
    )
    
    # 保存数据
    today = datetime.now().strftime("%Y-%m-%d")
    json_file = DATA_DIR / f"{today}_ASEI.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(sample_data, f, ensure_ascii=False, indent=2)
    
    # 生成报告
    report = generate_report(sample_data, web_data)
    print(report)
    
    # 保存报告
    md_file = DATA_DIR / f"{today}_ASEI_报告.md"
    with open(md_file, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"\n✅ 已保存到: {json_file}")
    print(f"✅ 已保存到: {md_file}")


if __name__ == "__main__":
    import sys
    # 支持命令行参数
    auto = "--no-search" not in sys.argv
    main(auto_fetch=auto)
