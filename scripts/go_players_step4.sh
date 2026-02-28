#!/bin/bash
# 步骤4: 构建验证
opencode run --model minimax-cn-coding-plan/MiniMax-M2.5 --dir ~/.openclaw/workspace/gomoku-web "
运行 npm run build 验证项目构建成功
" 2>&1

echo "$(date): 步骤4完成" >> /tmp/go_players_steps.log
