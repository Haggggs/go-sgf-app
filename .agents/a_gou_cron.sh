#!/bin/bash
# 阿狗健康管家 Cron 触发脚本

SCRIPT_DIR="/Users/galthran2027/.openclaw/workspace/.agents"
PYTHON="$SCRIPT_DIR/a_gou_queue_processor.py"

case "$1" in
    "morning")
        python3 "$PYTHON" --task "morning_greeting"
        ;;
    "exercise_morning")
        python3 "$PYTHON" --task "exercise_reminder"
        ;;
    "lunch")
        python3 "$PYTHON" --task "lunch_suggestion"
        ;;
    "exercise_afternoon")
        python3 "$PYTHON" --task "exercise_reminder"
        ;;
    "evening")
        python3 "$PYTHON" --task "evening_summary"
        ;;
    "weekly")
        python3 "$PYTHON" --task "weekly_report"
        ;;
    "medical_news")
        python3 /Users/galthran2027/.openclaw/workspace/agents/medical_news_generator.py
        ;;
    *)
        echo "Usage: $0 {morning|exercise_morning|lunch|exercise_afternoon|evening|weekly|medical_news}"
        ;;
esac
