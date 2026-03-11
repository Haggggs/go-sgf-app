#!/usr/bin/env python3
"""AI量化投资系统 v1.1"""

import requests
from datetime import datetime
from pathlib import Path

DATA_DIR = Path("~/.openclaw/workspace/knowledge/AI量化投资").expanduser()

class EastMoneyAPI:
    def __init__(self):
        self.base = "https://push2.eastmoney.com"
    
    def get_etf_list(self):
        try:
            url = f"{self.base}/api/qt/clist/get?pn=1&pz=30&po=1&np=1&ut=bd1d9ddb04089700cf9c27f6f7426281&fltt=2&invt=2&fid=f3&fs=m:1+t:23&fields=f1,f2,f3,f4,f12,f13,f14"
            resp = requests.get(url, timeout=10)
            return resp.json().get("data", [])[:20]
        except:
            return []
    
    def get_industry(self):
        try:
            url = f"{self.base}/api/qt/ulist/nc/get?fltt=2&fields=f1,f2,f3,f4,f12,f13,f14&secids=2.板块"
            resp = requests.get(url, timeout=10)
            return resp.json().get("data", [])[:15]
        except:
            return []

class TrendAnalyzer:
    def analyze(self, code="000300"):
        try:
            url = f"https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=1.{code}&fields1=f1,f2,f3,f4,f5,f6&fields2=f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61&klt=101&fqt=0&end=20500101&lmt=30"
            resp = requests.get(url, timeout=10)
            klines = resp.json().get("data", {}).get("klines", [])
            prices = [float(x.split(",")[2]) for x in klines]
            if len(prices) < 20:
                return {"error": "数据不足"}
            
            ma5 = sum(prices[-5:])/5
            ma10 = sum(prices[-10:])/10
            ma20 = sum(prices[-20:])/20
            
            if ma5 > ma10 > ma20:
                trend, signal = "上涨趋势", "买入"
            elif ma5 < ma10 < ma20:
                trend, signal = "下跌趋势", "观望"
            else:
                trend, signal = "震荡整理", "持有"
            
            return {"ma5": round(ma5,2), "ma10": round(ma10,2), "ma20": round(ma20,2), "trend": trend, "signal": signal}
        except Exception as e:
            return {"error": str(e)}

def generate():
    api = EastMoneyAPI()
    trend = TrendAnalyzer()
    
    lines = [f"# 🤖 AI量化投资日报", f"**{datetime.now().strftime('%Y-%m-%d %H:%M')}**\n"]
    
    # 趋势
    lines.append("## 📈 大趋势预测")
    for code, name in [("000300", "沪深300"), ("399006", "创业板"), ("000016", "上证50")]:
        r = trend.analyze(code)
        if "error" not in r:
            lines.append(f"**{name}**: MA5={r['ma5']} MA10={r['ma10']} MA20={r['ma20']}")
            lines.append(f"- 趋势: **{r['trend']}** | 信号: {r['signal']}\n")
    
    # ETF
    lines.append("## 🔥 热点ETF")
    etfs = api.get_etf_list()
    if etfs:
        hot = [(e.get("f14"), e.get("f3",0)) for e in etfs if e.get("f3",0) > 0]
        hot = sorted(hot, key=lambda x: x[1], reverse=True)[:5]
        lines.append("| 名称 | 涨幅 |")
        lines.append("|------|------|")
        for n, c in hot:
            lines.append(f"| {n} | {c:.2f}% |")
    
    # 行业
    lines.append("\n## 💰 行业资金")
    sectors = api.get_industry()
    if sectors:
        top = sorted(sectors, key=lambda x: x.get("f4",0), reverse=True)[:5]
        lines.append("| 行业 | 涨跌 | 主力净流入 |")
        lines.append("|------|------|------|")
        for s in top:
            inflow = s.get("f4",0)
            inflow_str = f"{inflow/10000:.1f}亿" if inflow>10000 else f"{inflow/1000:.0f}千万"
            lines.append(f"| {s.get('f14')} | {s.get('f3',0):.2f}% | {inflow_str} |")
    
    # 建议
    lines.append("\n## 💡 建议")
    lines.append("- 风险偏好: 稳健型")
    lines.append("- 推荐: 沪深300ETF, 中证500ETF, 红利ETF")
    lines.append("\n---\n*仅供参考，不构成投资建议*")
    
    return "\n".join(lines)

if __name__ == "__main__":
    content = generate()
    (DATA_DIR / f"AI量化投资_{datetime.now().strftime('%Y%m%d')}.md").write_text(content)
    print(content)
