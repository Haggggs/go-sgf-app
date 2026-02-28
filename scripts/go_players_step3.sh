#!/bin/bash
# 步骤3: 增加韩国棋手
opencode run --model minimax-cn-coding-plan/MiniMax-M2.5 --dir ~/.openclaw/workspace/gomoku-web "
在 src/data/players.ts 中添加更多韩国著名棋手：
- 曹薰铉 (1953年生)
- 刘昌赫 (1966年生)
- 崔哲瀚 (1986年生)
- 金志锡 (1989年生)
- 申真谞 (2000年生)
- 卞相壹 (1997年生)

每人包含完整字段
" 2>&1

echo "$(date): 步骤3完成" >> /tmp/go_players_steps.log
