#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日新闻定时发送任务
每天早上10:30自动发送当日新闻总结
"""

import asyncio
import logging
import schedule
import time
import sys
from datetime import datetime, timedelta
from pathlib import Path

# 添加系统路径
sys.path.append('/Users/galthran2027/.openclaw/workspace')

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/tmp/news_scheduler.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger('NewsScheduler')

class NewsScheduler:
    """新闻定时发送调度器"""
    
    def __init__(self):
        self.workspace = "/Users/galthran2027/.openclaw/workspace"
        self.python_executable = sys.executable
        
    def setup_schedule(self):
        """设置定时任务"""
        logger.info("🕐 设置每日新闻发送定时任务...")
        
        # 设置每天早上10:30执行
        schedule.every().day.at("10:30").do(self.send_news)
        
        logger.info("✅ 定时任务设置完成")
        logger.info("⏰ 执行时间: 每天 10:30")
        logger.info("📧 目标: gc666666@sina.com")
        
    async def send_news(self):
        """发送新闻邮件"""
        try:
            logger.info("🚀 开始执行每日新闻发送任务...")
            
            # 记录任务开始时间
            start_time = datetime.now()
            logger.info(f"🕐 任务开始时间: {start_time}")
            
            # 执行新闻发送
            result = await self.execute_news_send()
            
            # 记录任务结果
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            if result:
                logger.info(f"✅ 新闻发送成功! 用时: {duration:.2f}秒")
                logger.info(f"📧 发件人: qrqrrqqe@gmail.com")
                logger.info(f"📨 收件人: gc666666@sina.com")
                logger.info(f"📅 发送时间: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                logger.error(f"❌ 新闻发送失败! 用时: {duration:.2f}秒")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ 新闻发送任务异常: {str(e)}")
            return False
    
    async def execute_news_send(self) -> bool:
        """执行新闻发送"""
        try:
            # 导入新闻发送器
            from enhanced_news_sender import EnhancedNewsSender
            
            # 创建发送器实例
            sender = EnhancedNewsSender()
            
            # 执行发送
            return await sender.send_enhanced_news_email()
            
        except ImportError as e:
            logger.error(f"❌ 导入新闻发送器失败: {e}")
            return False
        except Exception as e:
            logger.error(f"❌ 执行新闻发送失败: {e}")
            return False
    
    def test_connection(self):
        """测试连接和配置"""
        logger.info("🔧 测试系统配置...")
        
        # 检查文件
        news_file = Path(self.workspace) / "todays_news_summary.md"
        if news_file.exists():
            logger.info(f"✅ 新闻文件存在: {news_file}")
            file_size = news_file.stat().st_size
            logger.info(f"📊 文件大小: {file_size} 字符")
        else:
            logger.error(f"❌ 新闻文件不存在: {news_file}")
            return False
        
        # 检查Python环境
        logger.info(f"✅ Python环境: {sys.executable}")
        logger.info(f"✅ Python版本: {sys.version}")
        
        # 检查依赖
        try:
            import asyncio
            logger.info("✅ asyncio: 可用")
        except ImportError:
            logger.error("❌ asyncio: 不可用")
            return False
        
        try:
            import schedule
            logger.info("✅ schedule: 可用")
        except ImportError:
            logger.error("❌ schedule: 不可用")
            return False
        
        logger.info("✅ 系统配置检查完成")
        return True
    
    def run_scheduler(self):
        """运行调度器"""
        logger.info("🚀 启动新闻定时发送调度器...")
        
        # 测试系统配置
        if not self.test_connection():
            logger.error("❌ 系统配置测试失败，退出")
            return False
        
        # 设置定时任务
        self.setup_schedule()
        
        logger.info("🎯 调度器已启动，等待执行...")
        logger.info("💡 按 Ctrl+C 停止调度器")
        
        try:
            # 主循环
            while True:
                # 检查并执行任务
                schedule.run_pending()
                
                # 短暂休眠
                time.sleep(30)  # 每30秒检查一次
                
                # 每分钟显示一次状态
                if datetime.now().second == 0:
                    logger.info(f"⏰ 当前时间: {datetime.now().strftime('%H:%M:%S')}")
                    logger.info("📊 等待下一个执行时间: 10:30")
                
        except KeyboardInterrupt:
            logger.info("🛑 收到停止信号，正在关闭调度器...")
        except Exception as e:
            logger.error(f"❌ 调度器异常: {str(e)}")
        finally:
            logger.info("👋 调度器已关闭")
        
        return True
    
    def setup_cron_job(self):
        """设置Cron任务（Linux/Mac）"""
        logger.info("⚙️ 配置Cron定时任务...")
        
        # 创建Cron命令
        python_script = Path(self.workspace) / "enhanced_news_sender.py"
        cron_command = f'cd {self.workspace} && {sys.executable} {python_script}'
        
        # 添加到当前用户的Cron
        try:
            import subprocess
            
            # 备份现有的crontab
            backup_result = subprocess.run(['crontab', '-l'], 
                                       capture_output=True, text=True)
            
            # 创建新的Cron条目
            cron_entry = f"# 每日新闻发送任务 - 自动添加\n"
            cron_entry += f"# 创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            cron_entry += f"30 10 * * * {cron_command}\n"
            
            # 备份现有的Cron
            if backup_result.returncode == 0:
                cron_entry += backup_result.stdout
            
            # 写入新的Cron
            subprocess.run(['crontab', '-'], input=cron_entry, text=True)
            
            logger.info("✅ Cron任务配置完成")
            logger.info("⏰ 执行时间: 每天 10:30")
            logger.info(f"📝 执行命令: {cron_command}")
            
            # 显示Cron列表
            result = subprocess.run(['crontab', '-l'], capture_output=True, text=True)
            if result.returncode == 0:
                logger.info("📋 当前Cron任务:")
                print(result.stdout)
            
            return True
            
        except Exception as e:
            logger.error(f"❌ 配置Cron任务失败: {e}")
            logger.info("💡 可以手动运行以下命令:")
            logger.info(f"   echo '30 10 * * * {cron_command}' | crontab -")
            return False

def main():
    """主函数"""
    scheduler = NewsScheduler()
    
    print("📰 每日新闻定时发送系统")
    print("=" * 50)
    print("🎯 功能: 每天早上10:30发送当日新闻总结")
    print("📧 收件人: gc666666@sina.com")
    print("📤 发件人: qrqrrqqe@gmail.com")
    print("📊 内容: 包含标题和详细内容的新闻汇总")
    print("=" * 50)
    
    # 选择运行模式
    print("\n🔧 选择运行模式:")
    print("1. 🕐 调度器模式（实时监控）")
    print("2. ⚙️ Cron任务模式（系统定时）")
    print("3. 🧪 立即发送测试")
    
    try:
        choice = input("\n请选择模式 (1/2/3): ").strip()
        
        if choice == "1":
            # 调度器模式
            print("\n🚀 启动调度器模式...")
            scheduler.run_scheduler()
            
        elif choice == "2":
            # Cron任务模式
            print("\n⚙️ 配置Cron任务...")
            success = scheduler.setup_cron_job()
            
            if success:
                print("\n✅ Cron任务配置成功!")
                print("🎯 系统将在每天10:30自动发送新闻")
            else:
                print("\n❌ Cron任务配置失败")
                
        elif choice == "3":
            # 立即发送测试
            print("\n🧪 立即发送测试邮件...")
            asyncio.run(scheduler.send_news())
            
        else:
            print("\n❌ 无效选择")
            
    except KeyboardInterrupt:
        print("\n🛑 用户取消操作")
    except Exception as e:
        print(f"\n❌ 操作失败: {e}")

if __name__ == "__main__":
    main()