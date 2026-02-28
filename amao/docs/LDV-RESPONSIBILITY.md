# 死活验证器（Life & Death Validator）开发职责分配

> 项目代号：LDV-2026
> 日期：2026-02-25
> 项目经理：Devvi
> 开发者：阿毛

---

## 🎯 核心原则

### Devvi 的职责
1. **计划制定** - 制定详细开发计划、里程碑、任务拆分
2. **进度监督** - 每小时检查阿毛开发进度，确保按时交付
3. **质量控制** - 审核代码质量、算法正确性、验收标准
4. **风险管理** - 识别技术风险、提出解决方案
5. **资源协调** - 确保开发环境、工具、文档就绪

### 阿毛的职责
1. **技术实现** - 按照计划完成代码开发
2. **算法实现** - 实现棋盘、气计算、眼位识别等核心算法
3. **测试验证** - 编写单元测试、验证算法正确性
4. **进度汇报** - 每小时向Devvi汇报开发进度
5. **问题反馈** - 及时向Devvi反馈技术难点和风险

---

## 📋 任务分配检查清单

### Devvi 的任务分配检查
1. [ ] 任务是否符合项目总体目标
2. [ ] 任务是否在项目路线图中的正确位置
3. [ ] 是否已经明确分配给阿毛
4. [ ] 是否有明确的质量标准和交付时间
5. [ ] 是否有进度监督机制

### 阿毛的任务接收检查
1. [ ] 理解任务需求和验收标准
2. [ ] 确认开发时间和资源
3. [ ] 计划具体实现方案
4. [ ] 准备开发环境
5. [ ] 确认可以向Devvi汇报进度

---

## 🚨 危险信号检查

### 开发过程中的危险信号
- 🚨 **需求变更**: 任务需求与项目计划不符
- 🚨 **计划偏离**: 随意变更开发优先级
- 🚨 **角色混乱**: Devvi直接参与代码开发
- 🚨 **进度延误**: 未按时汇报或交付
- 🚨 **质量下降**: 代码质量不达标

### 处理机制
```python
# 危险信号检测
def detect_danger_signals(current_task: Task) -> Signal[]:
    signals = []
    
    if not validate_against_plan(current_task.id):
        signals.append(Signal.PLAN_VIOLATION)
    
    if is_devvi_coding():
        signals.append(Signal.ROLE_CONFUSION)
    
    if task_overdue(current_task):
        signals.append(Signal.PROGRESS_DELAY)
    
    return signals
```

---

## 📊 质量标准

### 代码质量标准
- **TypeScript/Python**: 100%类型覆盖
- **ESLint**: 0警告，0错误
- **单元测试**: 核心算法100%覆盖
- **命名规范**: 驼峰命名，语义化

### 算法验收标准
- **气计算**: 与KataGo判断100%一致
- **提子逻辑**: 符合中国/日本规则
- **眼位识别**: 准确率>95%
- **劫判断**: 正确识别所有劫类型

---

## 📈 汇报机制

### 阿毛每小时汇报内容
```typescript
interface AmaoHourlyReport {
  timestamp: Date;
  taskId: string;
  progress: number; // 0-100
  completedFeatures: string[];
  currentWork: string;
  issues: string[];
  nextHourPlan: string;
  estimatedCompletion: Date;
}
```

### 汇报时间
- 每小时整点前5分钟
- 向Devvi发送开发进度
- 详细进度信息 + 问题反馈

---

## 🗓 项目阶段划分

### Phase 1 — MVP（1-1.5个月）
- [ ] 棋盘系统（9x9/13x13/19x19）
- [ ] SGF导入导出
- [ ] KataGo接入
- [ ] 基本死活判断

### Phase 2 — 专业验证（2个月）
- [ ] 唯一解检测
- [ ] 劫判断
- [ ] 共活判断
- [ ] 难度评分

### Phase 3 — 优化（2个月）
- [ ] 局部分析优化
- [ ] 批量验证
- [ ] 变化树裁剪

---

## ✅ 验收标准

### MVP 交付标准
- [ ] 能正确判断死/活
- [ ] 能识别SEKI
- [ ] 能识别KO
- [ ] 能判断唯一解
- [ ] 能导出SGF

### 质量标准
- [ ] TypeScript 100%覆盖
- [ ] ESLint 0错误
- [ ] 单元测试覆盖率>80%
- [ ] 算法准确率>95%

---

**文档更新时间**: 2026-02-25 08:53  
**下次更新**: 项目启动时

**承诺**: 严格按照计划执行，明确分工，加强监督，确保项目高质量交付。
