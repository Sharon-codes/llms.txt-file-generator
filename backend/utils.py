# Email utility 
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

def send_email_with_attachment(recipient_email, file_path):
    """Sends an email with an attachment."""
    # It is strongly recommended to use environment variables for your credentials in a production environment
    # For example: sender_email = os.environ.get('SENDER_EMAIL')
    sender_email = "sharon@tingotones.com"  # Replace with your email
    sender_password = "mjwp bahn lawn jdyy"      # Replace with your email password or an app-specific password

    # Create the email message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = "Your llms.txt file from Siftly is ready!"

    # Email body
    body = "Hi there,\n\nPlease find your generated llms.txt file attached.\n\nThanks for using Siftly!"
    msg.attach(MIMEText(body, 'plain'))

    # Attach the llms.txt file
    try:
        with open(file_path, "rb") as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f"attachment; filename= {os.path.basename(file_path)}")
        msg.attach(part)
    except Exception as e:
        print(f"Error attaching file: {e}")
        return False

    # Send the email via SMTP
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587) # Using Gmail as an example
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        print(f"Email sent successfully to {recipient_email}")
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False
