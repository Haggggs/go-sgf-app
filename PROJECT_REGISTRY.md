# PROJECT_REGISTRY.md - 项目注册表

## 团队成员

| 角色 | 名称 | 职责 | 状态 |
|------|------|------|------|
| CEO | Devi | 统筹协调、决策、任务分配、汇总汇报 | active |
| 技术 | amaoworker | 代码开发、技术实现、工具搭建 | active |
| 健康 | agou | 健康数据追踪、运动计划、饮食建议 | active |

---

## 协作规则

### 任务分配
- 健康类任务 → 交给 agou
- 技术类任务 → 交给 amaoworker
- 其他任务 → Devi 自己处理

### 协调机制
- 使用 STATE.yaml 作为唯一真相来源
- 子 Agent 完成后主动汇报给 Devi
- Devi 定期检查状态，调整优先级

### 沟通渠道
- Devi ↔ 用户：Feishu
- Devi ↔ 子Agent：sessions_spawn / sessions_send

---

## 历史项目

| 项目 | 状态 | 负责人 | 完成时间 |
|------|------|--------|----------|
| - | - | - | - |

---

*最后更新：2026-03-07 08:40*
