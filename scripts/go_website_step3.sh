#!/bin/bash
# 步骤3: 创建页面和路由
opencode run --model minimax-cn-coding-plan/MiniMax-M2.5 --dir ~/.openclaw/workspace/gomoku-web "
创建：
1. src/pages/Home.tsx - 首页，显示棋手列表
2. src/pages/PlayerDetail.tsx - 棋手详情页
3. 更新 src/App.tsx 添加路由配置
4. 添加样式让网站美观
最后运行 npm run build 验证
" 2>&1

echo "$(date): 步骤3完成" >> /tmp/go_website_steps.log
