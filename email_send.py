import smtplib

sender = "sonalthakur1160@gmail.com"
app_password = "YOUR_16_DIGIT_APP_PASSWORD"

receiver = ["sonalthakur1160@gmail.com", "sonalthakur.tech@gmail.com"]

subject = "Test from Python"
body = "I love Python"

message = f"Subject: {subject}\n\n{body}"

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, app_password)
server.sendmail(sender, receiver, message)
server.quit()

print("Email sent successfully")
