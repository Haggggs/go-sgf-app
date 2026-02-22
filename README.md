# 围棋Web App - 围棋对弈系统

围棋Web App是一个基于React + TypeScript的现代化围棋对弈系统，提供完整的在线围棋对弈、棋谱分析、数据抓取等功能。

## 🚀 功能特色

### 核心功能
- **围棋对弈**: 完整的19×19围棋对弈功能，支持中国规则
- **棋谱管理**: SGF棋谱的导入、导出和管理
- **计时系统**: 多种计时模式（读秒、累计、绝对）
- **标记工具**: 棋谱分析和标记功能
- **在线抓取**: 多源围棋网站数据抓取功能

### 技术特性
- **现代化前端**: React 18 + TypeScript + Vite
- **高性能渲染**: 60fps+流畅渲染，<16ms响应
- **类型安全**: 100% TypeScript类型覆盖
- **模块化设计**: 易于扩展和维护
- **完整测试**: 单元测试、集成测试、E2E测试

## 🛠️ 技术栈

### 前端技术
- **React 18**: 现代化UI框架
- **TypeScript**: 类型安全的JavaScript
- **Vite**: 快速构建工具
- **Redux Toolkit**: 状态管理
- **Tailwind CSS**: 现代化CSS框架

### 开发工具
- **ESLint**: 代码质量检查
- **Prettier**: 代码格式化
- **Jest**: 单元测试框架
- **React Testing Library**: 组件测试
- **Cypress**: E2E测试

### 后端服务
- **Node.js**: 后端运行环境
- **Express.js**: Web服务器
- **Socket.io**: 实时通信
- **MongoDB**: 数据存储
- **Redis**: 缓存服务

## 📦 安装与运行

### 环境要求
- Node.js 20.x 或更高版本
- npm 10.x 或更高版本
- 现代浏览器 (Chrome 90+, Firefox 88+, Edge 90+)

### 快速开始

```bash
# 克隆项目
git clone https://github.com/your-username/go-weiqi-web-app.git
cd go-weiqi-web-app

# 安装依赖
npm install

# 开发环境启动
npm run dev

# 生产环境构建
npm run build
npm run start
```

### Windows 11 本地运行

```bash
# Windows 特定启动脚本
npm run dev:win
npm run build:win
npm run start:win
```

## 📁 项目结构

```
src/
├── components/           # React组件
│   ├── game/            # 围棋游戏组件
│   ├── layout/          # 布局组件
│   └── common/          # 通用组件
├── services/            # 业务逻辑服务
│   └── game/            # 围棋服务
├── types/               # TypeScript类型定义
├── utils/               # 工具函数
├── __tests__/           # 测试文件
└── styles/              # 样式文件
```

## 🎯 核心功能模块

### 1. 围棋对弈系统
- **棋盘渲染**: 高性能19×19棋盘渲染
- **落子逻辑**: 完整的围棋规则实现
- **提子算法**: 中国围棋提子规则
- **打劫检测**: 防止无限循环
- **胜负判定**: 完整的胜负判定逻辑

### 2. 棋谱管理
- **SGF支持**: 完整的SGF格式支持
- **棋谱导入**: 支持多种棋谱格式
- **棋谱导出**: 标准SGF格式导出
- **棋谱分析**: 棋局分析和标记
- **棋谱比较**: 多个棋谱对比分析

### 3. 计时系统
- **读秒计时**: 标准围棋读秒功能
- **累计计时**: 累计时间记录
- **绝对计时**: 绝对时间控制
- **暂停继续**: 计时器暂停和继续
- **超时判定**: 超时判定和处理

### 4. 在线抓取功能
- **多源抓取**: 支持弈城、野狐、腾讯围棋
- **并行处理**: 多源并行数据获取
- **数据清洗**: 自动数据去重和验证
- **缓存机制**: 智能缓存提升性能
- **批量处理**: 支持批量棋谱处理

### 5. 玩家系统
- **玩家注册**: 用户注册和登录
- **个人主页**: 玩家个人资料
- **战绩统计**: 对战记录和统计
- **等级系统**: 段位等级系统
- **好友系统**: 好友和观战功能

## 🧪 测试

### 单元测试
```bash
npm run test:unit
```

### 集成测试
```bash
npm run test:integration
```

### E2E测试
```bash
npm run test:e2e
```

### 代码覆盖率
```bash
npm run test:coverage
```

## 🔧 开发配置

### 环境变量
```bash
# .env.local
NODE_ENV=development
PORT=3000
MONGODB_URI=mongodb://localhost:27017/go-weiqi
REDIS_URL=redis://localhost:6379
JWT_SECRET=your-secret-key
```

### 代码规范
```bash
# 代码检查
npm run lint

# 代码格式化
npm run format

# 修复代码
npm run lint:fix
```

## 🚀 部署

### Docker部署
```bash
# 构建镜像
docker build -t go-weiqi-web-app .

# 运行容器
docker run -p 3000:3000 go-weiqi-web-app
```

### 生产环境部署
```bash
# 构建生产版本
npm run build

# 启动生产服务器
npm run start
```

## 📚 文档

### API文档
- [API接口文档](./docs/api.md)
- [WebSocket接口](./docs/websocket.md)

### 开发文档
- [代码规范](./docs/code-style.md)
- [测试指南](./docs/testing.md)
- [部署指南](./docs/deployment.md)

## 🤝 贡献指南

我们欢迎所有形式的贡献！请查看 [CONTRIBUTING.md](./CONTRIBUTING.md) 了解详细信息。

### 开发流程
1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

### 代码规范
- 使用 TypeScript 和 React Hooks
- 遵循 ESLint 规范
- 编写测试用例
- 更新相关文档

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](./LICENSE) 文件了解详细信息。

## 🎯 路线图

### 近期计划
- [ ] 实时对战功能
- [ ] 移动端适配
- [ ] AI棋谱分析
- [ ] 云存储集成

### 长期规划
- [ ] 移动应用开发
- [ ] 跨平台支持
- [ ] 专业赛事支持
- [ ] 国际化支持

## 📞 联系方式

- **GitHub Issues**: [报告问题](https://github.com/your-username/go-weiqi-web-app/issues)
- **讨论组**: [GitHub Discussions](https://github.com/your-username/go-weiqi-web-app/discussions)
- **Email**: 开发团队联系方式

## 🙏 致谢

感谢所有为这个项目贡献的开发者和围棋爱好者！

---

**版本**: 1.0.0  
**最后更新**: 2026年2月23日  
**开发团队**: Devvi-阿毛团队