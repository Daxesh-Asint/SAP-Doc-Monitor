import smtplib
from email.message import EmailMessage

def send_email(subject, body, settings):
    """
    Send email to one or multiple recipients.
    EMAIL_RECEIVER can be a single email or comma-separated list.
    """
    msg = EmailMessage()
    msg["From"] = settings.EMAIL_SENDER
    
    # Handle multiple recipients - split by comma if present
    recipients = [email.strip() for email in settings.EMAIL_RECEIVER.split(',')]
    msg["To"] = ', '.join(recipients)
    
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT) as server:
        server.starttls()
        server.login(settings.EMAIL_SENDER, settings.EMAIL_PASSWORD)
        server.send_message(msg)
    
    print(f"✅ Email sent to {len(recipients)} recipient(s): {', '.join(recipients)}")
