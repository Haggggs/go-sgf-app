# SOP-005: 新项目启动流程

*版本: 1.1*
*更新: 2026-02-27*

---

## 📋 目的

规范新项目启动流程，确保遵循协作框架和SOP体系。

---

## 👥 职责分配

| 任务 | 负责角色 |
|------|----------|
| 提出需求 | 你 (需求方) |
| 分析需求 | Devi (指挥官) |
| 搜索现有库 | OpenCode (执行者) |
| 制定开发计划 | Devi |
| 创建项目目录 | Devi |
| GitHub创建仓库 | Devi |
| 添加到仪表盘 | Devi |
| 执行开发 | 阿毛/OpenCode |

---

## 🔄 启动流程

```
1. 你提出需求
   ↓
2. Devi分析需求
   ↓
3. OpenCode搜索现有库 ← 关键步骤！
   ↓
4. Devi制定开发计划
   ↓
5. Devi创建项目目录
   ↓
6. Devi GitHub创建仓库
   ↓
7. Devi添加到仪表盘
   ↓
8. 阿毛/OpenCode开始开发
```

---

## 📝 详细步骤

### Step 1: 需求确认
- **你** 明确项目目标
- **你** 确定核心功能

### Step 2: 分析需求
- **Devi** 拆解任务

### Step 3: 搜库（关键！）
- **OpenCode** 搜索GitHub
- **OpenCode** 查找类似项目/库
- **OpenCode** 评估复用可行性

### Step 4: 制定计划
- **Devi** 分配任务：
  - 哪些用现成库（OpenCode负责）
  - 哪些从头开发（阿毛负责）

### Step 5: 创建项目
- **Devi** 创建目录结构

### Step 6: GitHub同步
- **Devi** 创建远程仓库
- **Devi** 初始commit

### Step 7: 仪表盘更新
- **Devi** 编辑projects.json
- **Devi** 设置初始状态

### Step 8: 开始开发
- **阿毛/OpenCode** 干实事

---

## ✅ 检查清单

- [ ] **你** 需求文档化
- [ ] **Devi** 分析需求
- [ ] **OpenCode** 完成搜索
- [ ] **Devi** 制定开发计划
- [ ] **Devi** 创建项目目录
- [ ] **Devi** GitHub仓库创建
- [ ] **Devi** 添加到projects.json
- [ ] **阿毛/OpenCode** 开始开发

---

## 📝 项目模板

```json
{
  "name": "项目名",
  "folder": "文件夹名",
  "port": 端口号,
  "icon": "🎯",
  "desc": "描述",
  "status": "planning|running|paused|done",
  "category": "web|tool|development"
}
```
