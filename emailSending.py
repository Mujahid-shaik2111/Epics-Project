import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def send_email(sender_email, sender_password, recipient_email, subject, html_content):
    # Set up the MIME

    message = MIMEMultipart()
    message['From'] = sender_email
    message['To'] = recipient_email
    message['Subject'] = subject

    # Attach the HTML content
    message.attach(MIMEText(html_content, 'html'))

    try:
        # Establish a connection with the server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()  # Upgrade to secure connection

        # Login to the sender email account
        server.login(sender_email, sender_password)

        # Send the email
        server.sendmail(sender_email, recipient_email, message.as_string())
        print("Email sent successfully to " + recipient_email)

    except Exception as e:
        print(f"Failed to send email: {e}")

    finally:
        # Terminate the session
        server.quit()


# Example usage:
def send_mail(recipient):
    sender = "valivali842842@gmail.com"
    password = "xezv meur vuzd filq"
    subject = "HTML Email Test"
    html_content = """
    <html><head></head><body><a href = 'https://www.google.com/'>Google Link</a></body></html>
    """
    send_email(sender, password, recipient, subject, html_content)
