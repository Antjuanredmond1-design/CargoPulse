# modules/notifications.py
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

EMAIL_USER = "your_email@example.com"
EMAIL_PASS = "your_password"

def send_email(to_email, subject, body):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_USER
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)
        server.quit()
        print(f"Email sent to {to_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")

def notify_assignment(load, carrier_email, broker_email):
    subject = f"Load {load['id']} Assigned"
    body = f"Load {load['origin']} → {load['destination']} assigned to carrier {carrier_email}"
    send_email(carrier_email, subject, body)
    send_email(broker_email, subject, body)

def notify_delivery_complete(load, carrier_email, broker_email):
    subject = f"Load {load['id']} Delivered"
    body = f"Load {load['origin']} → {load['destination']} has been delivered by carrier {carrier_email}"
    send_email(carrier_email, subject, body)
    send_email(broker_email, subject, body)