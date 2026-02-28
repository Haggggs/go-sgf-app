#!/bin/bash
# 步骤1: 增加中国棋手
opencode run --model minimax-cn-coding-plan/MiniMax-M2.5 --dir ~/.openclaw/workspace/gomoku-web "
在 src/data/players.ts 中添加更多中国著名棋手：
- 俞斌 (1967年生)
- 刘小光 (1965年生)  
- 芈昱廷 (1991年生)
- 柯洁 (1997年生)
- 时越 (1991年生)
- 范廷钰 (1996年生)

每人包含：id, name, country: china, birthYear, rank, titles, image, bio, majorGames
" 2>&1

echo "$(date): 步骤1完成" >> /tmp/go_players_steps.log
