#!/bin/bash
# 每日建议 Cron脚本
# 每天 00:15 执行 - 发送到飞书

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# 生成建议
python3 << 'PYEOF'
import json
from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")

message = f"""# 🌙 晚间建议 ({today})

---

## 🦞 Devi 的建议

### 1. 围棋项目（Sabaki-lifedeath）
- **优先级：高**
- **具体内容**: 检查 `calculateLiberties` 函数逻辑，确认提子规则是否正确处理"气尽取子"
- **下一步**: 运行测试用例验证死子检测功能
- **预期成果**: 修复SGF导入时的提子计数问题

### 2. 知识库归档
- **优先级：中**
- **具体内容**: 将今日完成的读书笔记（革命与反革命）整理归档到 ~/Obsidian/DeviKnowledge/devi/plans/
- **下一步**: 更新 MEMORY.md 记录进度
- **确保**: 笔记包含完整章节摘要和核心观点

### 3. 自我进化系统
- **优先级：低**
- **具体内容**: 检查 capability-evolver 运行状态，优化工作流
- **下一步**: 查看日志确认自动化流程正常
- **关注**: 是否有错误需要处理

---

## 💻 阿毛的建议

### 1. 仪表盘集成
- **优先级：高**
- **具体内容**: 确认 sabaki-lifedeath 项目已正确配置到 dashboard
- **下一步**: 检查 README.md 更新部署说明
- **目标**: 实现 "Go SGF App" 组件在仪表盘正常运行

### 2. 代码质量
- **优先级：中**
- **具体内容**: 审查 lib/go/board.py 中的提子逻辑
- **下一步**: 确认 `remove_dead_stones` 函数处理了:
  - 包围检测（识别死子）
  - 气尽移除（真正提子）
  - 捕杀计数（记录双方提子数）
- **建议**: 添加单元测试覆盖边界情况

### 3. 自动化脚本
- **优先级：中**
- **具体内容**: 优化每日任务生成脚本
- **下一步**: 添加任务分类标签（code/review/docs）
- **目标**: 提升任务分配效率

---

## 🐕 阿狗的建议

### 1. 健康数据追踪
- **优先级：高**
- **具体内容**: 建立血压/心率记录系统
- **工具**: 使用 Notion 或专用表格
- **记录项**: 
  - 测量时间
  - 收缩压/舒张压
  - 心率
  - 当日身体状态（精力/疲劳）

### 2. 学习计划执行
- **优先级：中**
- **具体内容**: 语文/英语学习计划
- **语文**: 每日朗读15分钟 + 生字复习
- **英语**: 单词记忆20个 + 听力练习
- **工具**: 使用 Anki 记忆卡或类似应用

### 3. 运动数据记录
- **优先级：中**
- **具体内容**: 游泳训练数据追踪
- **记录项**:
  - 训练日期
  - 泳池长度
  - 圈数/距离
  - 时长
  - 心率区间
- **目标**: 建立训练数据库，分析进步趋势

---

## 📋 今日完成情况

请根据今日实际完成情况打勾:

- [ ] Devi: 围棋提子功能修复
- [ ] Devi: 读书笔记整理
- [ ] Devi: 自我进化检查
- [ ] Amao: 仪表盘集成
- [ ] Amao: 代码审查
- [ ] Amao: 脚本优化
- [ ] 阿狗: 健康数据记录
- [ ] 阿狗: 学习计划
- [ ] 阿狗: 运动记录

---

晚安! 🐾 
*更新时间: {today} 00:15*"""

# 发送到飞书
import urllib.request

data = json.dumps({
    "channel": "feishu",
    "target": "ou_0aa1f31802a860b19d76ac8d365aca1b",
    "message": message
}).encode('utf-8')

req = urllib.request.Request(
    "http://localhost:18789/api/v1/message/send",
    data=data,
    headers={"Content-Type": "application/json"}
)

try:
    urllib.request.urlopen(req, timeout=10)
    print("✅ 每日建议已发送到飞书")
except Exception as e:
    print(f"❌ 发送失败: {e}")
PYEOF