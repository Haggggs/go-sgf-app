# 贡献指南

感谢您对围棋Web App项目的兴趣！我们欢迎所有形式的贡献。

## 📋 贡献方式

### 报告问题
- 使用 GitHub Issues 报告 bug
- 提供详细的复现步骤
- 包含环境信息和错误日志

### 功能请求
- 在 GitHub Issues 中提出新功能请求
- 详细描述功能需求
- 说明使用场景和价值

### 代码贡献
- Fork 项目并创建特性分支
- 遵循代码规范
- 编写测试用例
- 提交 Pull Request

## 🚀 开发环境设置

### 前置要求
- Node.js 20.x+
- npm 10.x+
- Git

### 环境配置
```bash
# 克隆项目
git clone https://github.com/your-username/go-weiqi-web-app.git
cd go-weiqi-web-app

# 安装依赖
npm install

# 配置环境变量
cp .env.example .env.local
```

### 开发服务器
```bash
# 开发模式
npm run dev

# Windows特定开发
npm run dev:win
```

## 💻 代码规范

### TypeScript规范
```typescript
// 使用严格的类型定义
interface GameSettings {
  boardSize: number;
  showCoordinates: boolean;
}

// 避免使用 any
const badExample: any = someValue;
const goodExample: Stone | null = board[y][x];
```

### 组件规范
```typescript
// 函数式组件
const GameBoard: React.FC<GameBoardProps> = ({ gameState, onMove }) => {
  // 组件逻辑
  return (
    <div className="game-board">
      {/* JSX内容 */}
    </div>
  );
};
```

### 测试规范
```typescript
// 单元测试
describe('GameEngine', () => {
  it('should validate move correctly', () => {
    expect(validateMove(gameState, move)).toBe(true);
  });
});
```

## 📝 提交规范

### 提交信息格式
```
类型(范围): 简短描述

详细描述
```

### 提交类型
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式化
- `refactor`: 重构
- `test`: 测试相关
- `chore`: 构建或工具相关

### 示例
```
feat(game): 添加计时器功能

- 添加读秒计时功能
- 实现暂停和继续功能
- 添加超时判定逻辑

Fixes #123
```

## 🧪 测试指南

### 测试类型
- **单元测试**: 测试单个函数或组件
- **集成测试**: 测试组件间交互
- **E2E测试**: 测试完整用户流程

### 运行测试
```bash
# 单元测试
npm run test:unit

# 集成测试
npm run test:integration

# E2E测试
npm run test:e2e

# 代码覆盖率
npm run test:coverage
```

### 测试规范
```typescript
describe('围棋规则测试', () => {
  it('应该正确识别合法落子', () => {
    const gameState = createInitialGameState();
    const isValid = isValidMove(gameState, { x: 3, y: 3 });
    expect(isValid).toBe(true);
  });
});
```

## 🔍 Pull Request流程

### 1. Fork 和克隆
```bash
# Fork 项目到您的GitHub账户
git clone https://github.com/your-username/go-weiqi-web-app.git
cd go-weiqi-web-app
```

### 2. 创建特性分支
```bash
git checkout -b feature/amazing-feature
```

### 3. 开发和测试
```bash
# 编写代码
npm run build

# 运行测试
npm test

# 代码检查
npm run lint
```

### 4. 提交更改
```bash
git add .
git commit -m "feat(game): 添加新功能"
git push origin feature/amazing-feature
```

### 5. 创建Pull Request
- 在GitHub上创建Pull Request
- 填写标题和描述
- 关联相关Issues
- 确保所有检查通过

## 📋 Pull Request检查清单

### 代码质量
- [ ] 代码遵循项目规范
- [ ] 所有测试通过
- [ ] 代码覆盖率没有降低
- [ ] 没有引入新的lint错误

### 文档更新
- [ ] 功能相关文档已更新
- [ ] API文档已更新
- [ ] README已更新（如需要）

### 测试覆盖
- [ ] 新功能有相应测试
- [ ] 修复的bug有回归测试
- [ ] 测试通过率100%

### 描述信息
- [ ] PR标题清晰明确
- [ PR描述详细说明变更
- [ ] 关联相关Issue
- [ ] 包含测试截图（如需要）

## 🎨 界面贡献

### 设计规范
- 使用Tailwind CSS
- 保持响应式设计
- 遵循围棋设计语言
- 确保可访问性

### 组件贡献
```typescript
// 提供完整的组件定义
interface CustomBoardProps {
  size: number;
  stones: Stone[];
  onMove: (x: number, y: number) => void;
}

// 包含必要的样式和交互
export const CustomBoard: React.FC<CustomBoardProps> = ({
  size,
  stones,
  onMove
}) => {
  // 组件实现
};
```

## 🔧 工具和脚本

### 开发脚本
```bash
# 代码格式化
npm run format

# 类型检查
npm run type-check

# 构建检查
npm run build-check
```

### 调试工具
```bash
# 开发调试
npm run dev -- --debug

# 分析构建
npm run build -- --analyze
```

## 📚 文档贡献

### 文档类型
- API文档
- 组件文档
- 开发指南
- 部署文档

### 文档规范
- 使用Markdown格式
- 提供代码示例
- 保持文档更新
- 包含使用场景

## 🤝 社区参与

### 讨论和反馈
- GitHub Discussions
- Issue评论
- 邮件列表
- 社区会议

### 代码审查
- 积极参与代码审查
- 提供建设性反馈
- 遵循审查指南
- 尊重他人工作

## 🎯 最佳实践

### 代码质量
- 编写可读性强的代码
- 遵循KISS原则
- 避免过度设计
- 定期重构

### 测试实践
- 编写可测试的代码
- 保持测试独立性
- 模拟外部依赖
- 测试边界情况

### Git实践
- 频繁提交小更改
- 写清晰的提交信息
- 保持分支清洁
- 及时合并PR

## 📞 联系方式

如有问题，请通过以下方式联系我们：
- GitHub Issues
- GitHub Discussions
- 开发邮件列表

感谢您的贡献！🙏