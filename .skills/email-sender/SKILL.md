# Email Sender Skill

使用Gmail SMTP发送邮件，支持附件。

## 配置

**发件人 (Devi)**:
- 邮箱: qrqrrqqe@gmail.com
- App密码: btyk xful jmmd olzk

**常用收件人**:
- gc666666@sina.com (小小老大)

## 使用方法

### 1. 发送纯文本邮件

```python
from email_sender import send_email

# 发送给小小老大
send_email(
    to="gc666666@sina.com",
    subject="主题",
    body="正文内容"
)
```

### 2. 发送带附件的邮件

```python
send_email(
    to="gc666666@sina.com",
    subject="主题",
    body="正文内容",
    attachments=["/path/to/file.png"]
)
```

### 3. 发送给指定收件人

```python
send_email(
    to="other@email.com",
    subject="主题",
    body="正文",
    attachments=["image.png"]
)
```

## 命令行用法

```bash
python3 email_sender.py --to gc666666@sina.com --subject "测试" --body "内容"
python3 email_sender.py --to gc666666@sina.com --subject "图片" --body "正文" --attachment /path/to/image.png
```

## 技术细节

- 使用Gmail SMTP: smtp.gmail.com:587
- 支持TLS加密
- 支持多个附件
- 附件支持图片、PDF等常见格式
