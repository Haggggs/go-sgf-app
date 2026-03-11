#!/usr/bin/env python3
"""方正科技(600601)股价监控脚本"""

import requests
import json
import urllib.request
from datetime import datetime

# 配置
STOCK_CODE = "600601"  # 方正科技
TARGET_PRICE_1 = 10.0   # 第一个提醒价位
TARGET_PRICE_2 = 9.5    # 第二个提醒价位
SENT_FILE = "/Users/galthran2027/.openclaw/workspace/agents/.stock_alert_sent.txt"
TARGET = "ou_0aa1f31802a860b19d76ac8d365aca1b"

def get_stock_price():
    """获取方正科技实时价格"""
    try:
        # 使用东方财富免费接口
        url = f"https://push2.eastmoney.com/api/qt/stock/get?secid=1.{STOCK_CODE}&fields=f43,f44,f45,f46,f47,f48,f50,f51,f52,f55,f57,f58,f59,f60"
        resp = requests.get(url, timeout=10)
        data = resp.json()
        
        # 获取最新价（f43是最新价，单位是"分"）
        price = data.get("data", {}).get("f43")
        if price:
            return price / 100  # 分转元
        return None
    except Exception as e:
        print(f"获取价格失败: {e}")
        return None

def load_sent_prices():
    """加载已发送的价格记录"""
    try:
        with open(SENT_FILE, 'r') as f:
            return set(line.strip() for line in f if line.strip())
    except:
        return set()

def save_sent_price(price):
    """保存已发送的价格"""
    with open(SENT_FILE, 'a') as f:
        f.write(f"{price}\n")

def send_alert(price, level):
    """发送飞书通知"""
    import subprocess
    
    if level == 1:
        message = f"""⚠️ 方正科技(600601)价格提醒

当前价格: {price:.2f} 元

已达到第一目标价位（10元以下），可以关注买入机会！

监控时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"""
    else:
        message = f"""🚨 方正科技(600601)价格提醒

当前价格: {price:.2f} 元

已达到第二目标价位（9.5元以下），建议考虑买入！

监控时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"""

    # 使用subprocess调用openclaw命令
    cmd = [
        "openclaw", "message", "send",
        "--channel", "feishu",
        "--target", TARGET,
        "--message", message
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print(f"✅ 已发送{level}级提醒: 价格 {price}")
            return True
        else:
            print(f"❌ 发送失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 发送失败: {e}")
        return False

def main():
    print(f"\n{'='*50}")
    print(f"方正科技(600601)股价监控")
    print(f"{'='*50}")
    
    price = get_stock_price()
    if price is None:
        print("❌ 无法获取价格")
        return
    
    print(f"当前价格: {price:.2f} 元")
    
    # 加载已发送记录
    sent = load_sent_prices()
    
    # 检查是否需要提醒
    if price <= TARGET_PRICE_2 and f"9.5" not in sent:
        # 低于9.5元
        send_alert(price, 2)
        save_sent_price("9.5")
    elif price <= TARGET_PRICE_1 and f"10.0" not in sent and f"9.5" not in sent:
        # 低于10元（但未到9.5）
        send_alert(price, 1)
        save_sent_price("10.0")
    else:
        print(f"价格未达到提醒点位，继续监控...")
        print(f"目标1: {TARGET_PRICE_1}元, 目标2: {TARGET_PRICE_2}元")

if __name__ == "__main__":
    main()
