import smtplib
from email.mime.text import MIMEText
import os

MAIL_HOST = os.environ.get('MAIL_HOST','mailhog')
MAIL_PORT = int(os.environ.get('MAIL_PORT', 1025))

def send_new_user_email(username, to_email):
    body = f"New user registered: {username} ({to_email})"
    msg = MIMEText(body)
    msg['Subject'] = 'MiniBlog Notification - New User'
    msg['From'] = 'no-reply@mini-blog.local'
    msg['To'] = to_email
    try:
        with smtplib.SMTP(MAIL_HOST, MAIL_PORT) as s:
            s.sendmail(msg['From'], [to_email], msg.as_string())
    except Exception as e:
        print('Failed to send mail:', e)
