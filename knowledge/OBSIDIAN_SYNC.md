# 知识库完整文档

## 1. 核心知识库位置

### Obsidian (主要)
- **路径**: ~/Obsidian/DeviKnowledge/
- **状态**: 活跃使用中
- **同步**: 自动同步到iCloud

### 本地备份
- **路径**: ~/.openclaw/workspace/knowledge/
- **用途**: OpenClaw工作区备份

---

## 2. Obsidian 知识库结构

```
~/Obsidian/DeviKnowledge/
├── README.md
├── devi/
│   ├── roles.md          # 角色定义
│   ├── notes/            # 笔记
│   ├── plans/            # 21个计划文件
│   │   ├── clinical-*.md    # 临床内容脚本
│   │   ├── AI-patient-recruitment-*.pptx
│   │   └── DAILY_PLAN_*.md
│   └── reports/          # 报告
├── agou/
│   ├── health/           # 健康
│   ├── medical-literature/  # 医学文献
│   ├── suggestions/     # 建议
│   └── medical-research-*.md
├── amao/
│   ├── projects/         # 儿子项目
│   └── ...
├── projects/
│   ├── dashboard/       # 仪表盘
│   ├── weiqi/          # 围棋
│   └── competitive-analysis-*.md
└── lessons/             # 课程
```

---

## 3. 本地工作区

```
~/.openclaw/workspace/
├── projects/            # 项目代码
│   ├── go-sgf-app/     # 围棋打谱
│   ├── dashboard/      # 仪表盘
│   └── kanban-board/
├── scripts/            # 自动化脚本
│   └── daily_tasks.sh # 每日任务
├── memory/            # 每日记录
│   └── 2026-03-01.md
├── knowledge/         # 知识库备份
│   └── devi/
└── MEMORY.md          # 核心记忆
```

---

## 4. 同步机制

### 每日任务流程 (5点cron)
1. 执行 scripts/daily_tasks.sh
2. 生成报告 → 发送到邮箱
3. 保存到 Obsidian: ~/Obsidian/DeviKnowledge/
4. 同时保存到本地备份: ~/.openclaw/workspace/knowledge/devi/daily/

### 手动同步
```bash
# 同步到Obsidian
cp -r ~/.openclaw/workspace/knowledge/* ~/Obsidian/DeviKnowledge/
```

---

## 5. 关键约定

- **主要知识库**: Obsidian (~/Obsidian/DeviKnowledge/)
- **工作区**: ~/.openclaw/workspace/
- **每日任务产出**: 自动写入Obsidian
- **本地knowledge/**: 仅作备份，不作为主要入口
