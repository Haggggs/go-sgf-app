# SOP-007: SOP体系维护与同步

*版本: 1.1*
*更新: 2026-02-27*

---

## 📋 目的

规范SOP本身的维护、更新，同步流程，确保SOP体系持续优化。

---

## 👥 职责分配

| 任务 | 负责角色 |
|------|----------|
| SOP内容更新 | Devi |
| 同步到Obsidian | Devi |
| 同步到GitHub | Devi |
| 提出改进建议 | 你/阿毛/OpenCode |
| 定期review | Devi |

---

## 🔄 Review时机（三大时机）

### 时机1️⃣ 项目结束时

项目完成后的复盘：
- [ ] 回顾开发流程
- [ ] 讨论哪些流程可以优化
- [ ] 记录改进点

### 时机2️⃣ 项目进行中

项目进展中随时讨论：
- [ ] 发现流程卡点 → 及时反馈
- [ ] 有更好方案 → 随时讨论
- [ ] 职责不清 → 立即沟通

### 时机3️⃣ 定期Review

建议每周/每月：
- [ ] SOP执行情况
- [ ] 流程是否顺畅
- [ ] 是否有遗漏
- [ ] 需要新增SOP？

---

## 📝 同步原则

### ⚠️ 核心原则：立即同步

> **有改动就同步，不要等！**

### 同步流程

```
SOP更新 → 同步到Obsidian → 同步到GitHub
    ↓
 不是覆盖旧版本 → 保留版本历史
```

### 版本管理

- **不是覆盖** → 保留以前版本
- **每次更新** → 上传新版本文件
- **命名规范** → 文件名带版本号或日期

```
示例：
SOP-001-collaboration-v1.md
SOP-001-collaboration-v2.md
或
SOP-001-collaboration-2026-02-27.md
```

---

## 📝 同步步骤

### 1. 同步到Obsidian
```bash
cp ~/.openclaw/workspace/.../SOPs/*.md ~/Obsidian/.../SOPs/
```

### 2. 同步到GitHub
```bash
cd ~/.openclaw/workspace
git add amao/knowledge/devi/notes/SOPs/
git commit -m "docs: 更新SOP-xxx"
git push
```

---

## 📁 文件位置

| 位置 | 说明 |
|------|------|
| Workspace | ~/.openclaw/workspace/amao/knowledge/devi/notes/SOPs/ |
| Obsidian | ~/Obsidian/DeviKnowledge/devi/notes/SOPs/ |
| GitHub | openclaw-workspace/amao/knowledge/devi/notes/SOPs/ |

---

## ✅ 检查清单

### 内容更新时
- [ ] 更新SOP内容
- [ ] **立即**同步到Obsidian
- [ ] **立即**同步到GitHub（新版本）
- [ ] 保留旧版本

### Review时机
- [ ] 项目结束时复盘
- [ ] 项目进行中随时讨论
- [ ] 定期review

---

## ⚠️ 重要原则

1. **有改动就同步** → 不要等
2. **三处一致** → Workspace/Obsidian/GitHub
3. **版本保留** → 不覆盖，只新增
4. **及时讨论** → 项目中/结束都可以提
