#!/bin/bash

# 每日新闻定时发送设置脚本
# 功能：设置每天早上10:30自动发送新闻总结

echo "📰 每日新闻定时发送系统"
echo "========================="

# 设置工作目录
WORKSPACE="/Users/galthran2027/.openclaw/workspace"
PYTHON_EXECutable=$(which python3)

echo "🔧 系统配置:"
echo "   工作目录: $WORKSPACE"
echo "   Python路径: $PYTHON_EXECutable"
echo ""

# 检查文件是否存在
if [ ! -f "$WORKSPACE/enhanced_news_sender.py" ]; then
    echo "❌ 错误: 新闻发送脚本不存在"
    echo "   路径: $WORKSPACE/enhanced_news_sender.py"
    exit 1
fi

if [ ! -f "$WORKSPACE/todays_news_summary.md" ]; then
    echo "❌ 错误: 新闻总结文件不存在"
    echo "   路径: $WORKSPACE/todays_news_summary.md"
    exit 1
fi

echo "✅ 文件检查通过"
echo ""

# 设置Cron任务
CRON_COMMAND="cd $WORKSPACE && $PYTHON_EXECutable enhanced_news_sender.py"

echo "⚙️ 配置Cron定时任务..."
echo "   执行时间: 每天 10:30"
echo "   执行命令: $CRON_COMMAND"
echo ""

# 备份现有的crontab
if crontab -l 2>/dev/null | grep -q "enhanced_news_sender.py"; then
    echo "⚠️ 警告: 已存在新闻发送的Cron任务"
    echo "   是否覆盖? (y/N)"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        # 备份现有crontab
        crontab -l > /tmp/crontab_backup_$(date +%Y%m%d_%H%M%S) 2>/dev/null
        echo "   已备份现有Cron任务到 /tmp/"
        
        # 移除现有的新闻发送任务
        crontab -l 2>/dev/null | grep -v "enhanced_news_sender.py" | crontab -
        echo "   已清理现有任务"
    else
        echo "   取消操作"
        exit 0
    fi
fi

# 创建新的Cron条目
CRON_ENTRY="# 每日新闻发送任务 - 自动添加"
CRON_ENTRY="$CRON_ENTRY\n# 创建时间: $(date '+%Y-%m-%d %H:%M:%S')"
CRON_ENTRY="$CRON_ENTRY\n30 10 * * * $CRON_COMMAND"
CRON_ENTRY="$CRON_ENTRY\n"

# 获取现有的crontab（如果有）
EXISTING_CRON=$(crontab -l 2>/dev/null || echo "")

# 合并Cron任务
FULL_CRON="$CRON_ENTRY$EXISTING_CRON"

# 写入新的Cron
echo "$FULL_CRON" | crontab -

echo "✅ Cron任务配置成功!"
echo ""

# 显示当前的Cron任务
echo "📋 当前Cron任务列表:"
crontab -l

echo ""
echo "🎉 定时任务设置完成!"
echo "⏰ 执行时间: 每天 10:30"
echo "📧 发送内容: 当日新闻总结（标题+详细内容）"
echo "📨 收件人: gc666666@sina.com"
echo "📤 发件人: qr666666@gmail.com"
echo ""
echo "💡 使用说明:"
echo "   • 任务已设置为系统定时任务"
echo "   • 每天早上10:30会自动发送新闻总结"
echo "   • 新闻包含完整标题和详细内容描述"
echo "   • 如需修改或取消，请使用 'crontab -e' 命令"
echo ""
echo "🔧 管理命令:"
echo "   crontab -e    # 编辑Cron任务"
echo "   crontab -l    # 查看Cron任务"
echo "   crontab -r    # 删除所有Cron任务"
echo ""
echo "🎊 每日新闻系统已配置完成!"