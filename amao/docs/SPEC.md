# 围棋选手介绍网站 - 规格文档

## 1. 项目概述

- **项目名称**: Go Masters - 围棋棋手介绍网站
- **项目类型**: 单页应用 (SPA)
- **核心功能**: 展示中日韩著名围棋选手的个人简介、照片、生涯重要棋谱等信息
- **目标用户**: 围棋爱好者、学习者

## 2. 技术栈

- React 18 + TypeScript
- Vite (构建工具)
- React Router (路由)
- CSS Modules / Tailwind CSS

## 3. UI/UX 规格

### 3.1 布局结构

- **Header**: 固定顶部，包含网站Logo和导航
- **Hero区域**: 首页大Banner，展示围棋文化
- **选手列表**: 卡片式布局，按国家分组
- **选手详情页**: 完整信息展示
- **Footer**: 版权信息

### 3.2 响应式断点

- Mobile: < 768px (单列)
- Tablet: 768px - 1024px (双列)
- Desktop: > 1024px (三列)

### 3.3 视觉设计

**色彩方案**:

- 主色: #1a1a2e (深蓝黑)
- 次色: #16213e (深蓝)
- 强调色: #e94560 (中国红)
- 日韩配色: #0f3460 (靛蓝)
- 背景: #0f0f1a (近黑)
- 文字: #eaeaea (浅灰白)
- 卡片背景: #1f1f3a

**字体**:

- 标题: "Noto Serif SC", serif (中文衬线)
- 正文: "Noto Sans SC", sans-serif
- 数字/排名: "Oswald", sans-serif

**间距系统**:

- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px
- 2xl: 48px

### 3.4 组件

1. **Navigation**: 顶部导航，包含国家筛选
2. **PlayerCard**: 选手卡片，展示头像、姓名、国籍、段位
3. **PlayerDetail**: 详情页面
4. **GameRecord**: 棋谱展示组件
5. **CountryFilter**: 国家筛选器

## 4. 数据结构

### 选手信息

```typescript
interface Player {
  id: string;
  name: string;
  nameCn: string;
  nameJa: string;
  nameKo: string;
  country: "china" | "japan" | "korea";
  rank: string;
  birthDate: string;
  birthPlace: string;
  avatar: string;
  bio: string;
  achievements: string[];
  notableGames: GameRecord[];
}

interface GameRecord {
  id: string;
  opponent: string;
  result: "win" | "loss";
  date: string;
  event: string;
  sgf?: string;
}
```

## 5. 棋手数据

### 中国棋手 (6人)

1. 柯洁 - 九段
2. 聂卫平 - 九段
3. 常昊 - 九段
4. 古力 - 九段
5. 李世石 - 九段 (韩国归化)
6. 芈昱廷 - 九段

### 日本棋手 (5人)

1. 井山裕太 - 九段
2. 坂田荣男 - 九段
3. 藤泽秀行 - 九段
4. 武宫正树 - 九段
5. 小林光一 - 九段

### 韩国棋手 (5人)

1. 李昌镐 - 九段
2. 李世石 - 九段
3. 朴廷桓 - 九段
4. 申真谞 - 九段
5. 曹薰铉 - 九段

## 6. 页面结构

### 首页 `/`

- Hero区域 + 围棋文化介绍
- 国家筛选标签
- 选手卡片网格

### 详情页 `/player/:id`

- 选手头像和基本信息
- 个人简介
- 生涯成就
- 重要棋谱列表

## 7. 动画效果

- 页面切换: fade-in 0.3s
- 卡片悬停: scale(1.02) + shadow增强
- 列表项: stagger动画

## 8. 验收标准

- [x] 首页正确显示所有选手卡片
- [x] 可按国家筛选
- [x] 点击卡片进入详情页
- [x] 详情页显示完整信息
- [x] 响应式布局正常
- [x] 无控制台错误
