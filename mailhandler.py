import smtplib
from email.message import EmailMessage

mail_id = "pandeyritesh76788@gmail.com"
app_pwd =  "dntmcwhtaixwadfw"


def send_email(to, subject, text):
    msg = EmailMessage()
    msg["From"] = mail_id
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(text)

    with smtplib.SMTP("smtp.gmail.com", 587) as con:
        con.starttls()
        con.login(mail_id, app_pwd)
        con.send_message(msg)


def send_openacn_email(to, name, acn, pwd):
    text = f'''
Hello {name},

We have successfully opened your account with following credentials.

Account No = {acn}
Password = {pwd}

Kindly change your password on first login.

Thanks
ABC Bank
Noida
'''

    send_email(to, "Account Opened", text)


def send_closeacn_email(to, name, otp):
    text = f'''
Hello {name},

Here is the OTP to close your account.

OTP = {otp}

Kindly share with Bank Admin.

Thanks
ABC Bank
Noida
'''

    send_email(to, "Account Closing OTP", text)


def send_fpotp_email(to, name, otp):
    text = f'''
Hello {name},

Here is the OTP to recover your password.

OTP = {otp}

Kindly share with Bank Admin.

Thanks
ABC Bank
Noida
'''

    send_email(to, "Password Recover OTP", text)