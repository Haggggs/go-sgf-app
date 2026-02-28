# T004围棋规则引擎完整实现计划

## 目标
1. 完整实现中国规则（目前部分完成）
2. 添加日本规则
3. 添加韩国规则
4. 对局时可以选择规则
5. 打开SGF棋谱时自动识别规则

## 规则差异

### 中国规则
- 棋盘交叉点落子
- 提子计算气数
- 死子自动移除
- 终局：双方停一手后数子
- 贴目：黑贴3又3/4子（7.5目）

### 日本规则
- 棋盘交叉点落子
- 提子计算气数
- 死子保留到终局
- 终局：双方停一手后提子
- 贴目：黑贴6.5目

### 韩国规则
- 与日本规则类似
- 终局计算方式不同
- 贴目：黑贴6.5目

## 实现步骤

### 1. 创建规则类型定义
```typescript
type RuleType = 'chinese' | 'japanese' | 'korean';
```

### 2. 创建规则引擎核心
- 规则选择状态
- 提子逻辑差异
- 终局判断差异
- 胜负计算差异

### 3. 添加SGF解析
- 解析SGF中的规则标签
- 自动识别规则
- 手动覆盖选项

### 4. 添加UI控件
- 规则选择下拉菜单
- 当前规则显示
- SGF规则提示

## 文件结构
- src/rules/ruleEngine.ts - 规则引擎核心
- src/rules/chineseRules.ts - 中国规则
- src/rules/japaneseRules.ts - 日本规则  
- src/rules/koreanRules.ts - 韩国规则
- src/components/RuleSelector.tsx - 规则选择组件
- src/utils/sgfParser.ts - SGF解析器