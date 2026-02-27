# SOP-003: 项目进度同步到仪表盘

*版本: 1.1*
*更新: 2026-02-27*

---

## 📋 目的

确保项目进度能实时同步到个人仪表盘，便于全局掌控。

---

## 👥 职责分配

| 任务 | 负责角色 |
|------|----------|
| 编辑projects.json | Devi (指挥官) |
| 更新项目状态 | Devi |
| 刷新页面验证 | 阿毛/OpenCode |

---

## 🔄 同步机制

仪表盘通过 `projects.json` 配置文件驱动。

```
projects/dashboard/projects.json
         ↓
    自动读取
         ↓
    仪表盘显示
```

---

## 📝 更新步骤

### 1. 编辑配置文件

**Devi** 打开 `projects/dashboard/projects.json`

### 2. 更新项目状态

```json
{
  "name": "项目名",
  "folder": "文件夹名",
  "port": 端口号,
  "icon": "🎯",
  "desc": "描述",
  "status": "running|paused|stopped",
  "category": "web|development"
}
```

### 3. 刷新仪表盘

访问 http://localhost:5190/ 点击刷新按钮 → **阿毛/OpenCode验证**

---

## 📋 状态说明

| status | 含义 |
|--------|------|
| running | 运行中 |
| paused | 暂停/开发中 |
| stopped | 已停止 |

---

## ✅ 检查清单

- [ ] **Devi** 编辑projects.json
- [ ] **阿毛/OpenCode** 刷新页面验证
- [ ] 状态显示正确
