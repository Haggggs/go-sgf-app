#!/usr/bin/env python3
"""处理阿狗消息队列并发送"""
import os
import json
import subprocess
import sys

QUEUE_FILE = os.path.expanduser("~/.openclaw/workspace/.a_gou_queue.txt")
SENT_FILE = os.path.expanduser("~/.openclaw/workspace/.a_gou_sent.txt")

def send_message(channel, target, message):
    """使用message工具发送消息"""
    cmd = [
        "openclaw", "message", "send",
        "--channel", channel,
        "--target", target,
        "--message", message
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0

def main():
    if not os.path.exists(QUEUE_FILE):
        print("队列文件不存在")
        return
    
    # 读取已发送记录
    sent = set()
    if os.path.exists(SENT_FILE):
        with open(SENT_FILE) as f:
            sent = set(f.read().strip().split("\n"))
    
    # 处理队列
    new_queue = []
    with open(QUEUE_FILE) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            # 检查是否已发送
            if line in sent:
                continue
            
            parts = line.split("|", 3)
            if len(parts) >= 4:
                timestamp, channel, target, message = parts[0], parts[1], parts[2], parts[3]
                
                if send_message(channel, target, message):
                    print(f"已发送: {message}")
                    sent.add(line)
                else:
                    new_queue.append(line)
            else:
                new_queue.append(line)
    
    # 保存已发送记录
    with open(SENT_FILE, "w") as f:
        f.write("\n".join(sent))
    
    # 保存未发送的消息
    with open(QUEUE_FILE, "w") as f:
        f.write("\n".join(new_queue))
    
    print(f"处理完成: {len(sent)} 条已发送")

if __name__ == "__main__":
    main()
