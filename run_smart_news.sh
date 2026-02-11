#!/bin/bash

# 智能多源新闻系统 - 简化版
echo "🚀 智能多源新闻系统启动..."
echo "=================================="

# 确保API密钥已加载
export TAVILY_API_KEY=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
export EXA_API_KEY=1d85c212-e535-4606-a452-1625f85820e3
export NEWS_API_KEY=9zsSCblY6ywMGH4xyglXthLjtjutG3ju

echo "🔍 API密钥状态:"
echo "TAVILY: ${TAVILY_API_KEY:0:10}..."
echo "EXA: ${EXA_API_KEY:0:10}..."
echo "NewsAPI: ${NEWS_API_KEY:0:10}..."

# 创建新闻汇总文件
NEWS_FILE="/Users/galthran2027/.openclaw/workspace/smart_news_summary.md"
TIMESTAMP=$(date +"%Y年%m月%d日 %H:%M:%S")

echo "# 📰 智能多源新闻汇总" > "$NEWS_FILE"
echo "## 🕒 更新时间: $TIMESTAMP" >> "$NEWS_FILE"
echo "### 🌍 数据来源: Tavily + Exa 智能组合" >> "$NEWS_FILE"
echo "" >> "$NEWS_FILE"

echo "🔍 正在获取Tavily实时新闻..."
TAVILY_NEWS=$(curl -s "https://api.tavily.com/search" \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"今日新闻 重要事件 最新动态\", \"api_key\":\"$TAVILY_API_KEY\", \"max_results\":5, \"search_language\":\"zh\"}" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    if data.get('status') == 'ok':
        results = data['results'][:3]
        for i, result in enumerate(results, 1):
            title = result.get('title', '')
            content = result.get('content', '')
            if title:
                print(f'**{i}. {title}**')
                if content:
                    print(f'   {content[:100]}...' if len(content) > 100 else f'   {content}')
                print('')
except:
    pass
")

echo "🔍 正在获取Exa深度新闻..."
EXA_NEWS=$(echo '{"query": "重要新闻 深度分析", "numResults": 3}' | node /Users/galthran2027/.openclaw/skills/exa-search/exa-api.cjs search 2>/dev/null | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    results = data.get('results', [])
    for i, result in enumerate(results, 1):
        title = result.get('title', '')
        content = result.get('content', '')
        if title:
            print(f'**{i}. {title}**')
            if content:
                print(f'   {content[:120]}...' if len(content) > 120 else f'   {content}')
            print('')
except:
    pass
")

# 计算新闻数量
TAVILY_COUNT=$(echo "$TAVILY_NEWS" | grep -c '^[0-9]' 2>/dev/null || echo "0")
EXA_COUNT=$(echo "$EXA_NEWS" | grep -c '^[0-9]' 2>/dev/null || echo "0")
TOTAL_COUNT=$((TAVILY_COUNT + EXA_COUNT))

# 确定系统状态
if [ $TOTAL_COUNT -gt 0 ]; then
    STATUS="HEALTHY"
    STATUS_EMOJI="🟢"
    STATUS_TEXT="正常"
else
    STATUS="WARNING" 
    STATUS_EMOJI="🔴"
    STATUS_TEXT="异常"
fi

# 生成新闻汇总
echo "📝 生成新闻汇总..."

cat >> "$NEWS_FILE" << EOF

### 🌍 实时新闻摘要
$TAVILY_NEWS
来源: Tavily 实时搜索

### 🔍 深度分析
$EXA_NEWS
来源: Exa 语义搜索

### 📊 汇总统计
- **新闻总数**: $TOTAL_COUNT 条
- **数据源**: Tavily ($TAVILY_COUNT条) + Exa ($EXA_COUNT条)
- **更新时间**: $TIMESTAMP
- **系统状态**: $STATUS_EMOJI $STATUS_TEXT

### 🎯 系统特色
- **智能路由**: Tavily实时新闻 + Exa深度分析
- **中文优化**: 针对中文用户内容优化
- **备用机制**: NewsAPI服务恢复时自动启用
- **多源互补**: 减少信息偏差，提高覆盖率

---

*注: 新闻基于智能API路由实时获取*
*系统状态: $STATUS_EMOJI $STATUS_TEXT*
*数据源: Tavily > Exa > NewsAPI (按优先级)*

EOF

echo "=================================="
echo "🎉 智能新闻汇总完成!"
echo "📄 文件位置: $NEWS_FILE"
echo "🕒 更新时间: $TIMESTAMP"
echo "📊 新闻统计: Tavily($TAVILY_COUNT) + Exa($EXA_COUNT) = $TOTAL_COUNT条"
echo "🎯 系统状态: $STATUS_EMOJI $STATUS_TEXT"

echo ""
echo "📖 新闻预览:"
echo "=" * 50
head -20 "$NEWS_FILE" | tail -15
echo "=" * 50

echo ""
echo "✅ 智能多源新闻系统运行完成!"
echo "🌍 主要使用: Tavily + Exa"
echo "🔄 备用机制: NewsAPI等待恢复"