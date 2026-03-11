#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""每日问候脚本 - 输出今天的日期和星期"""

from datetime import datetime

# 星期几的中文表示
weekday_names = ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日']

# 获取当前日期
today = datetime.now()

# 格式化输出
date_str = today.strftime('%Y-%m-%d')
weekday = weekday_names[today.weekday()]

print(f"今天是 {date_str}，{weekday}")
