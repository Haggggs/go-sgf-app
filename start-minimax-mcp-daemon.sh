#!/bin/bash
cd /Users/galthran2027/.openclaw/workspace

export MINIMAX_API_KEY="sk-cp-9KnyDxRWKcdRgyNwhFsLg35cgJqVcq0EYtcerea8vAXqvMp8B1e6T_TqBwsev8L5DBqFqn6h8kNptxrO3UdB3MxqAwBqymEpc0aiYA68R8-sawiZrHZ6PSg"
export MINIMAX_MCP_BASE_PATH="/Users/galthran2027/.openclaw/minimax-output"
export MINIMAX_API_HOST="https://api.minimaxi.com"

exec nohup /Users/galthran2027/.local/bin/uvx minimax-coding-plan-mcp --transport stdio >> ~/.openclaw/logs/minimax-mcp.log 2>> ~/.openclaw/logs/minimax-mcp.error.log &
echo $! > ~/.openclaw/minimax-mcp.pid
