# OpenClaw Cron 飞书通知设置最佳实践

> 创建时间: 2026-02-27
> 验证状态: ✅ 已测试有效

## 问题背景

OpenClaw cron任务发送飞书通知经常失败，原因是：
1. systemEvent类型不会转发到外部频道
2. 复杂的message指令在isolated session中无法正确执行
3. 投递配置不正确

## 最终解决方案

### 正确的cron命令格式

```bash
TARGET="ou_0aa1f31802a860b19d76ac8d365aca1b"

openclaw cron add \
  --name "任务名称" \
  --cron "0 8 * * *" \
  --message "⚠️ 简短消息内容" \
  --tz "Asia/Shanghai" \
  --to "$TARGET" \
  --channel feishu \
  --deliver \
  --best-effort-deliver
```

### 关键参数

| 参数 | 必须 | 说明 |
|------|------|------|
| `--cron` | ✅ | cron表达式 |
| `--message` | ✅ | 简短消息（越短越好） |
| `--tz` | ✅ | 时区 |
| `--to` | ✅ | 飞书用户ID |
| `--channel feishu` | ✅ | 投递到飞书 |
| `--deliver` | ✅ | 启用投递 |
| `--best-effort-deliver` | ✅ | 投递失败不中断 |

### 经验总结

1. **消息简短优先**：越长失败率越高
2. **不要用message工具指令**：isolated session不知道发给谁
3. **announce模式会自动投递**：agent的输出会通过announce发送
4. **必须加--best-effort-deliver**：大幅提高成功率
5. **使用cron工具**：不是schedule或其他

## 已验证的Cron列表

| 名称 | 时间 | 状态 |
|------|------|------|
| daily-tasks | 05:00 | ✅ |
| evening-suggestions | 00:15 | ✅ |
| agou-morning | 08:00 | ✅ |
| agou-exercise-morning | 09:30 | ✅ |
| agou-lunch | 12:00 | ✅ |
| agou-exercise-afternoon | 16:00 | ✅ |
| agou-evening | 20:00 | ✅ |
| agou-medical-research | 10:00 | ✅ |

## 故障排除

### 常见错误

1. **"Action send requires a target"**
   - 原因：尝试在message中让agent用message工具
   - 解决：不要加message工具指令，让announce自动投递

2. **投递失败 (not-delivered)**
   - 原因：消息太长或系统问题
   - 解决：缩短消息，加--best-effort-deliver

3. **systemEvent不转发**
   - 原因：使用了systemEvent类型
   - 解决：使用agentTurn（默认）

## 相关文件

- AGENTS.md: Cron设置规范
- Cron jobs: ~/.openclaw/cron/jobs.json
- Email backup: email-sender skill

---

*最后更新: 2026-02-27 01:51*
