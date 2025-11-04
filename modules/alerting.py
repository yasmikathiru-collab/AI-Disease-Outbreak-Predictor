# modules/alerting.py
import smtplib
from email.message import EmailMessage
import os

def send_email_alert(subject, body, to_email):
    """Send email using environment vars: ALERT_SMTP, ALERT_USER, ALERT_PASS"""
    smtp_server = os.environ.get("ALERT_SMTP")
    smtp_port = int(os.environ.get("ALERT_PORT", 587))
    user = os.environ.get("ALERT_USER")
    passwd = os.environ.get("ALERT_PASS")
    if not (smtp_server and user and passwd):
        return False, "SMTP credentials not set"
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = to_email
    msg.set_content(body)
    try:
        with smtplib.SMTP(smtp_server, smtp_port) as s:
            s.starttls()
            s.login(user, passwd)
            s.send_message(msg)
        return True, "Sent"
    except Exception as e:
        return False, str(e)
