import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

# Read the image
with open('/tmp/dashboard_v26.png', 'rb') as f:
    img_data = f.read()

# Config
sender = 'qrqrrqqe@gmail.com'
password = 'btyk xful jmmd olzk'
receiver = 'galthran2027@163.com'

# Create message
msg = MIMEMultipart()
msg['From'] = sender
msg['To'] = receiver
msg['Subject'] = '个人仪表盘2.6截图'

body = '这是个人仪表盘2.6的截图'
msg.attach(MIMEText(body, 'plain'))

# Attach image
image = MIMEImage(img_data, name='dashboard_v26.png')
image.add_header('Content-Disposition', 'attachment', filename='dashboard_v26.png')
msg.attach(image)

# Send
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(sender, password)
server.sendmail(sender, receiver, msg.as_string())
server.quit()

print('Email sent successfully!')
