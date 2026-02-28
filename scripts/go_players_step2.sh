#!/bin/bash
# 步骤2: 增加日本棋手
opencode run --model minimax-cn-coding-plan/MiniMax-M2.5 --dir ~/.openclaw/workspace/gomoku-web "
在 src/data/players.ts 中添加更多日本著名棋手：
- 赵治勋 (1955年生)
- 武宫正树 (1951年生)
- 石田芳夫 (1952年生)
- 加藤正夫 (1947年生)
- 小林觉 (1959年生)
- 山下敬吾 (1978年生)

每人包含完整字段
" 2>&1

echo "$(date): 步骤2完成" >> /tmp/go_players_steps.log
