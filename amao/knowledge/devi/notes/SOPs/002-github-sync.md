# SOP-002: GitHub同步与存档

*版本: 1.1*
*更新: 2026-02-27*

---

## 📋 目的

规范代码开发过程中的GitHub同步流程，确保代码安全存档和多端同步。

---

## 👥 职责分配

| 任务 | 负责角色 |
|------|----------|
| git pull 拉最新 | 阿毛/OpenCode |
| 开发中commit | 阿毛/OpenCode |
| commit信息规范 | 阿毛/OpenCode |
| git push 推送 | 阿毛/OpenCode |
| 验证远程显示 | Devi (审核) |

---

## 🔄 同步流程

```
开发前：确保本地与GitHub同步
   ↓
开发中：定期commit（重要节点）
   ↓
开发后：最终push + 验证
```

---

## 📝 同步检查清单

### 开发前
- [ ] `git fetch` 拉取最新 → **阿毛/OpenCode**
- [ ] `git pull` 合并最新 → **阿毛/OpenCode**
- [ ] 确保无未提交的更改

### 开发中
- [ ] 重要功能完成后立即commit → **阿毛/OpenCode**
- [ ] commit信息清晰描述做了什么 → **阿毛/OpenCode**
- [ ] 避免大批量commit

### 开发后
- [ ] `git push` 推送到远程 → **阿毛/OpenCode**
- [ ] 验证GitHub页面显示正确 → **阿毛/OpenCode**
- [ ] 更新projects.json状态 → **Devi**

---

## 📝 Commit信息规范

```
类型: 描述

类型:
- feat: 新功能
- fix: 修复
- refactor: 重构
- docs: 文档
- chore: 杂项
```

---

## 📁 仓库列表 (Haggggs)

- go-weiqi-web-app
- gomoku-web
- Sabaki
- life-death-validator (私有)
- openclaw-workspace
