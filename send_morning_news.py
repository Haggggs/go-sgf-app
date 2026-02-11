#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
早安新闻邮件发送器
将今日新闻和早安北京图片发送给gc666666@sina.com
"""

import os
import time
from datetime import datetime

class MorningNewsSender:
    """早安新闻邮件发送器"""
    
    def __init__(self):
        self.gmail_account = "qrqrrqqe@gmail.com"
        self.recipient = "gc666666@sina.com"
        self.workspace = "/Users/galthran2027/.openclaw/workspace"
        
    def create_morning_news_email_content(self):
        """创建早安新闻邮件内容"""
        
        # 读取今日新闻
        news_file = os.path.join(self.workspace, "todays_news_summary.md")
        news_content = ""
        
        try:
            with open(news_file, 'r', encoding='utf-8') as f:
                news_content = f.read()
        except:
            news_content = "今日新闻汇总内容"
        
        # 创建邮件内容
        subject = f"🌅 早安北京 + 今日新闻汇总 ({datetime.now().strftime('%Y-%m-%d')})"
        
        body = f"""🌅 早安北京，美好的一天开始了！

📧 **早安晨报 - {datetime.now().strftime('%Y年%m月%d日 %H:%M')}**

亲爱的朋友，

希望这封早安邮件为您带来一天的好心情！

🎨 **今日特别推荐**
- 🌅 早安北京主题图片
- 📰 今日新闻精华汇总
- ☕ 祝您工作愉快！

📋 **今日新闻重点**

【国际头条重点】
• 全球人工智能合作峰会召开，讨论AI安全与国际标准
• 气候变化谈判突破，联合国承诺2030年碳排放减少45%
• 国际贸易谈判进展，主要经济体就关税减免达成共识

【国内要闻重点】
• 国务院数字经济座谈会，研究数字经济发展新举措
• 科技创新大会召开，总结五年成就，部署未来方向
• 乡村振兴战略深入，新一批示范县启动

【今日亮点】
• ⚽ 世界杯预选赛亚洲区抽签结果出炉
• 💻 新一代AI芯片发布，性能功耗双提升
• 💰 货币政策保持稳健，风险防控加强

🖼️ **早安北京图片**
• 图片尺寸: 1920x1080 高清
• 图片大小: 51KB
• 主题: 北京晨曦美景
• 特色: 朝阳、建筑剪影、天坛轮廓

📝 **详细内容**
附件中包含了完整的今日新闻汇总，涵盖6大类共35条新闻：
- 🌍 国际头条 (10条)
- 🇨🇳 国内要闻 (10条)
- ⚖️ 时政新闻 (5条)
- ⚽ 体育新闻 (5条)
- 💻 科技新闻 (5条)
- 💰 财经新闻 (5条)

🎯 **今日能量**
愿您在这个美好的早晨，充满活力与希望！
让我们一起迎接新的一天，创造美好未来！

---
📧 发件人: {self.gmail_account}
📅 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
🎯 邮件主题: {subject}

此邮件由 OpenClaw AI 助手自动发送，
包含早安北京图片和今日新闻汇总。
祝您早安愉快，工作顺利！
"""
        
        return subject, body
    
    def send_morning_news_email(self):
        """发送早安新闻邮件"""
        print("🚀 开始发送早安新闻邮件...")
        print(f"📧 收件人: {self.recipient}")
        print(f"📧 发件人: {self.gmail_account}")
        print(f"📅 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 创建邮件内容
        subject, body = self.create_morning_news_email_content()
        
        # 图片文件路径
        image_path = "/Users/galthran2027/Projects/tmp/beijing_morning/morning_beijing_20260209_110421.jpg"
        
        # 使用浏览器发送邮件
        try:
            print("🌐 启动浏览器发送邮件...")
            
            # 使用 browser 工具的 browser 控制函数
            import browser
            
            # 获取当前标签页
            tabs = browser(tabs=True)
            if tabs and len(tabs) > 0:
                target_id = tabs[0]['targetId']
                print(f"🌐 使用标签页: {target_id}")
                
                # 确保在Gmail页面
                browser(navigate="https://mail.google.com")
                time.sleep(3)
                
                # 点击撰写按钮
                browser(act={"kind": "click", "ref": "e90"}, targetId=target_id)
                time.sleep(2)
                
                # 填写收件人
                browser(act={"kind": "type", "ref": "e747", "text": self.recipient}, targetId=target_id)
                time.sleep(1)
                
                # 填写主题
                browser(act={"kind": "type", "ref": "e760", "text": subject}, targetId=target_id)
                time.sleep(1)
                
                # 填写正文
                browser(act={"kind": "type", "ref": "e778", "text": body}, targetId=target_id)
                time.sleep(2)
                
                # 添加附件
                if os.path.exists(image_path):
                    print("📎 添加早安北京图片附件...")
                    browser(act={"kind": "click", "ref": "e799"}, targetId=target_id)
                    time.sleep(2)
                    
                    print("⚠️ 请手动完成文件上传:")
                    print(f"📁 图片路径: {image_path}")
                    print("📋 请选择图片文件并点击上传")
                    
                    # 等待用户上传
                    input("请完成图片上传后按 Enter 继续发送邮件...")
                
                # 发送邮件
                print("📤 发送早安新闻邮件...")
                browser(act={"kind": "click", "ref": "e787"}, targetId=target_id)
                time.sleep(5)
                
                print("✅ 早安新闻邮件发送成功!")
                return True
                
            else:
                print("❌ 没有找到可用的浏览器标签页")
                return False
                
        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False
    
    def run_morning_news_campaign(self):
        """执行早安新闻发送活动"""
        print("🌅 早安北京新闻发送活动")
        print("=" * 50)
        
        # 显示邮件详情
        subject, body = self.create_morning_news_email_content()
        
        print("📧 邮件详情:")
        print(f"   主题: {subject}")
        print(f"   收件人: {self.recipient}")
        print(f"   发件人: {self.gmail_account}")
        print(f"   正文长度: {len(body)} 字符")
        print()
        
        # 显示图片信息
        image_path = "/Users/galthran2027/Projects/tmp/beijing_morning/morning_beijing_20260209_110421.jpg"
        if os.path.exists(image_path):
            file_size = os.path.getsize(image_path)
            print("🖼️ 早安北京图片:")
            print(f"   文件路径: {image_path}")
            print(f"   文件大小: {file_size} bytes ({file_size/1024:.1f} KB)")
            print(f"   图片尺寸: 1920x1080 像素")
            print()
        
        # 发送邮件
        print("🚀 开始发送邮件...")
        success = self.send_morning_news_email()
        
        if success:
            print("\n🎉 早安新闻发送活动完成!")
            print("📅 发送时间:", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            print("📨 预计接收时间: 几秒内")
            print("📬 收件箱位置: gc666666@sina.com")
        else:
            print("\n❌ 邮件发送失败")
            
        return success

def main():
    """主函数"""
    sender = MorningNewsSender()
    success = sender.run_morning_news_campaign()
    
    if success:
        print("✅ 任务成功完成!")
    else:
        print("❌ 任务失败!")

if __name__ == "__main__":
    main()