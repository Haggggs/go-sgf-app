#!/bin/bash
# 每日5点自动任务生成脚本
# 生成4-5项高影响力任务并执行

DATE=$(date +%Y-%m-%d)
TASKS_FILE="$HOME/.openclaw/workspace/.daily_tasks.txt"

# 随机选择任务模板
TASK_TEMPLATES=(
  "内容创作：撰写临床试验AI应用短视频脚本"
  "研究调研：分析临床AI竞品最新动态"
  "应用开发：为现有项目构建新功能"
  "人脉拓展：调研潜在合作伙伴"
  "个人成长：阅读专业书籍并总结"
  "日语学习：完成今日日语课程"
  "亲子互动：与儿子讨论学习计划"
  "健康优化：研究游泳训练科学方法"
)

# 随机选择3-5个任务
NUM_TASKS=$((3 + RANDOM % 3))
echo "# 每日任务 - $DATE" > "$TASKS_FILE"
echo "" >> "$TASKS_FILE"

for i in $(seq 1 $NUM_TASKS); do
  INDEX=$((RANDOM % ${#TASK_TEMPLATES[@]}))
  echo "$i. ${TASK_TEMPLATES[$INDEX]}" >> "$TASKS_FILE"
done

echo "" >> "$TASKS_FILE"
echo "---" >> "$TASKS_FILE"
echo "生成时间: $(date)" >> "$TASKS_FILE"

# 发送通知到Feishu
curl -s -X POST "http://localhost:18789/api/v1/message/send" \
  -H "Content-Type: application/json" \
  -d "{\"channel\":\"feishu\",\"target\":\"ou_0aa1f31802a860b19d76ac8d365aca1b\",\"message\":\"🌅 早安！今日任务已生成：\n\n$(cat $TASKS_FILE)\"}" \
  2>/dev/null || echo "通知发送失败"

echo "$(date): 每日任务已生成"
