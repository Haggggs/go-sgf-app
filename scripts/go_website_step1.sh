#!/bin/bash
# 步骤1: 创建棋手数据类型和初始数据
opencode run --model minimax-cn-coding-plan/MiniMax-M2.5 --dir ~/.openclaw/workspace/gomoku-web "
创建 src/types/index.ts 文件，定义 Player 接口包含：id, name, country, birthYear, rank, title, image, bio, majorGames等字段。
然后创建 src/data/players.ts 文件，包含中日韩各2-3名著名棋手的数据。
" 2>&1

echo "$(date): 步骤1完成" >> /tmp/go_website_steps.log
