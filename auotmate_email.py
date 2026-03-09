import smtplib

ob = smtplib.SMTP("smtp.gmail.com", 587)
ob.starttls()

ob.login("sardarjawad395@gmail.com", "Jawad@4697")

msg = "Subject: Test\n\nEmail sent successfully!"
ob.sendmail(
    "sardarjawad395@gmail.com",
    "jahangirjawad@gmail.com",
    msg
)

ob.quit()
print("Email sent successfully ✅")
