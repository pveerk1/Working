import smtplib
from email.message import EmailMessage
from datetime import datetime

message = EmailMessage()

message["Subject"] = "RESOLVED: DNS Service Issue and Device Compromise—All Issues Remediated"
message["From"] = "network-monitor@d522.wgu.internal"
message["To"] = "stakeholders@d522.wgu.internal"

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

message.set_content(f"""
Dear Stakeholders,

This is an automated notification to inform you that the DNS service issue and all related device compromises have been successfully resolved.

Affected Devices:

PC2
IP Address: 192.168.20.101

PC3
IP Address: 192.168.30.101

SVR1
IP Address: 192.168.20.210

SVR2
IP Address: 192.168.30.210

DNS Configuration Restored:

Primary DNS Server: 10.10.10.10
Secondary DNS Server: 10.10.10.20

Resolution Timestamp:
{timestamp}

Best regards,
Network Monitoring System
""")

smtp = smtplib.SMTP("smtp.d522.wgu.internal", 1025)
smtp.send_message(message)
smtp.quit()

print("Resolution email sent successfully.")
