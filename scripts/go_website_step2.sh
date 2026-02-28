#!/bin/bash
# 步骤2: 创建组件
opencode run --model minimax-cn-coding-plan/MiniMax-M2.5 --dir ~/.openclaw/workspace/gomoku-web "
创建以下组件：
1. src/components/PlayerCard/PlayerCard.tsx - 棋手卡片组件
2. src/components/Navigation/Navigation.tsx - 导航组件
3. src/components/CountryFilter/CountryFilter.tsx - 国家筛选组件
每个组件要有完整的样式和功能。
" 2>&1

echo "$(date): 步骤2完成" >> /tmp/go_website_steps.log
