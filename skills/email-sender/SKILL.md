---
name: email-sender
description: Email sending functionality using Chrome and Gmail through Browser Relay. Automate email composition and sending with pre-configured Google accounts.
---

# Email Sender

This skill enables automated email sending using Chrome and Gmail through Browser Relay. It leverages pre-configured Google accounts to compose and send emails without requiring external email libraries.

## Overview

The Email Sender provides:
- **Automated Gmail access** through Browser Relay
- **Email composition** with dynamic content
- **File attachments** support
- **Batch email sending** capabilities
- **Email templates** for common use cases

## Core Features

### 1. Gmail Login and Access
```python
# Access Gmail with pre-configured account
email_sender = EmailSender()
email_sender.login_to_gmail()
```

### 2. Email Composition
```python
# Compose and send email
email_sender.send_email(
    to="recipient@example.com",
    subject="Test Email",
    body="This is a test email from Browser Relay",
    cc=None,
    bcc=None
)
```

### 3. File Attachments
```python
# Send email with attachments
email_sender.send_email_with_attachments(
    to="recipient@example.com",
    subject="Report",
    body="Please find the attached report",
    attachments=["/path/to/file1.pdf", "/path/to/file2.xlsx"]
)
```

## Setup and Configuration

### Prerequisites
1. **Chrome browser** with Google account logged in
2. **Browser Relay** extension connected
3. **OpenClaw Gateway** running
4. **Email permissions** granted to the browser

### Configuration
```json
{
  "email_sender": {
    "gmail_url": "https://mail.google.com",
    "wait_time": 5,
    "max_retries": 3,
    "default_sender": "your-google-account@gmail.com"
  }
}
```

## Usage Examples

### Basic Email Sending
```python
from email_sender import EmailSender

# Initialize email sender
sender = EmailSender()

# Send a simple email
sender.send_email(
    to="gc666666@sina.com",
    subject="测试邮件",
    body="这是一封通过Browser Relay发送的测试邮件",
    cc=None,
    bcc=None
)
```

### Email with Attachments
```python
# Send email with file attachments
sender.send_email_with_attachments(
    to="gc666666@sina.com",
    subject="月度报告",
    body="请查收本月的工作报告",
    attachments=[
        "/path/to/report.pdf",
        "/path/to/data.xlsx"
    ]
)
```

### Batch Email Sending
```python
# Send multiple emails
recipients = [
    "person1@example.com",
    "person2@example.com", 
    "person3@example.com"
]

for recipient in recipients:
    sender.send_email(
        to=recipient,
        subject="重要通知",
        body=f"这是一封发送给 {recipient} 的通知邮件"
    )
```

## Advanced Features

### Email Templates
```python
# Pre-defined email templates
templates = {
    "welcome": {
        "subject": "欢迎加入我们的服务",
        "body": "Dear {name},\n\nWelcome to our service!..."
    },
    "notification": {
        "subject": "重要通知",
        "body": "This is an important notification..."
    }
}

# Use template
email_content = templates["welcome"]
email_content["body"] = email_content["body"].format(name="User")
```

### Email Scheduling
```python
# Schedule email for future sending
sender.schedule_email(
    to="recipient@example.com",
    subject="Scheduled Email",
    body="This email was scheduled for later",
    send_time="2026-02-10 09:00:00"
)
```

### Email Tracking
```python
# Track email sending status
status = sender.send_email_with_tracking(
    to="recipient@example.com",
    subject="Trackable Email",
    body="Please track this email"
)

print(f"Email status: {status['status']}")
print(f"Message ID: {status['message_id']}")
```

## Integration with Other Skills

### Integration with News Manager
```python
class EnhancedNewsManager:
    def __init__(self):
        self.email_sender = EmailSender()
    
    def send_daily_news_report(self, recipient):
        news_data = self.generate_daily_news()
        
        email_body = self.format_news_as_email(news_data)
        
        self.email_sender.send_email(
            to=recipient,
            subject=f"每日新闻报告 - {datetime.now().strftime('%Y-%m-%d')}",
            body=email_body,
            cc=None,
            bcc=None
        )
```

### Integration with Research Skills
```python
class ResearchReporter:
    def __init__(self):
        self.email_sender = EmailSender()
    
    def send_research_report(self, recipient, research_data):
        report = self.format_research_report(research_data)
        
        self.email_sender.send_email_with_attachments(
            to=recipient,
            subject=f"研究报告 - {research_data['topic']}",
            body=report,
            attachments=research_data.get('files', [])
        )
```

## Methods

### Core Email Methods
```python
class EmailSender:
    def __init__(self):
        self.browser = BrowserRelayCore()
        self.session_active = False
    
    def login_to_gmail(self):
        """Access Gmail with logged-in account"""
        self.browser.navigate("https://mail.google.com")
        self.wait_for_gmail_load()
    
    def send_email(self, to, subject, body, cc=None, bcc=None):
        """Compose and send email"""
        self.compose_email(to, subject, body, cc, bcc)
        self.send_composed_email()
    
    def compose_email(self, to, subject, body, cc=None, bcc=None):
        """Compose email draft"""
        # Fill recipient field
        self.fill_recipient(to)
        
        # Fill subject
        self.fill_subject(subject)
        
        # Fill body
        self.fill_body(body)
        
        # Fill CC if provided
        if cc:
            self.fill_cc(cc)
        
        # Fill BCC if provided
        if bcc:
            self.fill_bcc(bcc)
    
    def send_email_with_attachments(self, to, subject, body, attachments=None):
        """Send email with file attachments"""
        self.compose_email(to, subject, body)
        
        if attachments:
            self.add_attachments(attachments)
        
        self.send_composed_email()
```

### Browser Interaction Methods
```python
class EmailSender:
    def fill_recipient(self, email):
        """Fill recipient email field"""
        recipient_field = self.browser.wait_for_element("input[name='to']")
        recipient_field.clear()
        recipient_field.send_keys(email)
    
    def fill_subject(self, subject):
        """Fill email subject field"""
        subject_field = self.browser.wait_for_element("input[name='subjectbox']")
        subject_field.clear()
        subject_field.send_keys(subject)
    
    def fill_body(self, body):
        """Fill email body"""
        body_field = self.browser.wait_for_element("div[role='textbox']")
        body_field.send_keys(body)
    
    def fill_cc(self, cc_emails):
        """Fill CC field"""
        cc_button = self.browser.wait_for_element("//div[contains(text(),'CC')]")
        cc_button.click()
        
        cc_field = self.browser.wait_for_element("input[name='cc']")
        cc_field.clear()
        cc_field.send_keys(cc_emails)
    
    def fill_bcc(self, bcc_emails):
        """Fill BCC field"""
        bcc_button = self.browser.wait_for_element("//div[contains(text(),'BCC')]")
        bcc_button.click()
        
        bcc_field = self.browser.wait_for_element("input[name='bcc']")
        bcc_field.clear()
        bcc_field.send_keys(bcc_emails)
    
    def add_attachments(self, file_paths):
        """Add file attachments"""
        attach_button = self.browser.wait_for_element("//div[contains(text(),'Attach')]")
        attach_button.click()
        
        # Wait for attachment dialog
        attachment_dialog = self.browser.wait_for_element("input[type='file']", timeout=10)
        
        # For each file, add attachment
        for file_path in file_paths:
            if os.path.exists(file_path):
                # Note: Browser automation for file uploads can be complex
                # May need to use specific upload mechanisms
                self.browser.upload_file(attachment_dialog, file_path)
    
    def send_composed_email(self):
        """Send the composed email"""
        send_button = self.browser.wait_for_element("//div[contains(text(),'Send')]")
        send_button.click()
        
        # Wait for send confirmation
        self.browser.wait_for_element("div[role='alert']", timeout=10)
```

### Error Handling and Validation
```python
class EmailSender:
    def validate_email_address(self, email):
        """Validate email address format"""
        import re
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(email_pattern, email) is not None
    
    def validate_email_content(self, to, subject, body):
        """Validate email content before sending"""
        errors = []
        
        if not to:
            errors.append("Recipient email is required")
        elif not self.validate_email_address(to):
            errors.append("Invalid email address format")
        
        if not subject:
            errors.append("Email subject is required")
        
        if not body:
            errors.append("Email body is required")
        
        return errors
    
    def safe_send_email(self, to, subject, body, cc=None, bcc=None):
        """Send email with validation and error handling"""
        # Validate content
        errors = self.validate_email_content(to, subject, body)
        
        if errors:
            raise ValueError(f"Email validation failed: {', '.join(errors)}")
        
        try:
            self.send_email(to, subject, body, cc, bcc)
            return {"status": "success", "message": "Email sent successfully"}
        except Exception as e:
            return {"status": "error", "message": f"Failed to send email: {str(e)}"}
```

## Workflow Examples

### 1. Daily Summary Email
```python
def send_daily_summary():
    sender = EmailSender()
    
    with sender:
        # Access Gmail
        sender.login_to_gmail()
        
        # Prepare daily summary
        summary = generate_daily_summary()
        
        # Send summary email
        sender.send_email(
            to="gc666666@sina.com",
            subject=f"每日汇总 - {datetime.now().strftime('%Y-%m-%d')}",
            body=summary
        )
```

### 2. Research Report Email
```python
def send_research_report(research_data, recipient):
    sender = EmailSender()
    
    with sender:
        sender.login_to_gmail()
        
        # Format research report
        report_html = format_research_report_html(research_data)
        
        # Send with attachments
        sender.send_email_with_attachments(
            to=recipient,
            subject=f"研究报告: {research_data['topic']}",
            body=report_html,
            attachments=research_data.get('files', [])
        )
```

### 3. Automated Notifications
```python
def send_notifications(recipients, message):
    sender = EmailSender()
    
    with sender:
        sender.login_to_gmail()
        
        for recipient in recipients:
            sender.send_email(
                to=recipient,
                subject="系统通知",
                body=message
            )
```

## Configuration File

### settings.json
```json
{
  "email_settings": {
    "gmail_url": "https://mail.google.com",
    "wait_timeout": 30,
    "retry_attempts": 3,
    "default_sender": "your-google-account@gmail.com",
    "attachment_max_size": "25MB",
    "enable_tracking": false
  },
  "templates": {
    "greeting": "您好，\n\n",
    "closing": "\n\n祝好，\n发件人",
    "signature": "此致\n敬礼"
  }
}
```

## Best Practices

### 1. Email Content
- Use clear and descriptive subjects
- Keep content professional and concise
- Include proper greetings and closings
- Proofread before sending

### 2. Security Considerations
- Never include sensitive information in logs
- Use secure connections (HTTPS)
- Be cautious with attachment handling
- Follow email service terms of use

### 3. Performance Optimization
- Use batch processing for multiple emails
- Implement proper error handling and retries
- Cache frequently used templates
- Monitor sending success rates

## Troubleshooting

### Common Issues
- **Login failed**: Check browser relay connection and Google account status
- **Field not found**: Use correct element selectors and wait for page load
- **File upload failed**: Verify file paths and browser upload capabilities
- **Send timeout**: Increase wait times and check network connectivity

### Debug Mode
```python
sender = EmailSender()
sender.set_debug_mode(True)
sender.enable_screenshots(True)
```

## File Structure
```
email-sender/
├── SKILL.md
├── scripts/
│   ├── __init__.py
│   ├── email_sender.py      # Main email sending functionality
│   ├── gmail_integration.py  # Gmail-specific integration
│   ├── templates.py         # Email template management
│   └── utils.py            # Helper functions
├── templates/
│   ├── email_templates.json
│   └── notification_templates.json
└── config/
    └── email_settings.json
```