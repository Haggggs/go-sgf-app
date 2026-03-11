# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

### Email (Gmail SMTP)

- **User email**: gc666666@sina.com （这是用户的邮箱！不要发错！）
- **Gmail account**: qrqrrqqe@gmail.com
- **Gmail password**: GCclaw008$ （用于YouTube/Google登录）
- **SMTP**: smtp.gmail.com:587
- **Password**: erqg wcvl ljzd koxm
- **Library**: Python smtplib + email

---

### 微博开放API

- **AppId**: 5273846770302977
- **AppSecret**: (已记录，安全保管)

---

### Copaw (第二个AI Agent)

- **路径**: ~/.copaw/
- **启动命令**: 
  ```bash
  cd ~/.copaw && ~/.copaw/venv/bin/copaw app &
  ```
- **关闭命令**: 
  ```bash
  ps aux | grep copaw  # 找PID
  kill <PID>
  ```
- **检查运行**: `ps aux | grep copaw`
