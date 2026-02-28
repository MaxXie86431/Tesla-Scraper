import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()
password = os.environ['GOOGLE_APP_PASSWORD']
receiver_email = os.environ['RECEIVER_EMAIL']
receiver_email2 = os.environ['SECOND_RECEIVER_EMAIL']
receiver_email3 = os.environ['THIRD_RECEIVER_EMAIL']
receiver_email4 = os.environ['FOURTH_RECEIVER_EMAIL'] #second email is optional
sender_email = os.environ['SENDER_EMAIL']



def send_email(contents):
    msg = EmailMessage()
    msg["Subject"] = "Tesla Inventory Update"
    msg["From"] = sender_email
    msg["To"] = receiver_email, receiver_email2, receiver_email3, receiver_email4 #delete receiver_email2 if you don't want to send to a second email
    msg.set_content(contents)

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(sender_email, password)
        smtp.send_message(msg)

    print("Email sent successfully!")
