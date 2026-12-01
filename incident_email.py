
import smtplib
from email.message import EmailMessage
from datetime import datetime

msg = EmailMessage()
msg["Subject"] = "URGENT: Device Compromise Detected—Immediate Attention Required"
msg["From"] = "network-monitor@d522.wgu.internal"
msg["To"] = "stakeholders@d522.wgu.internal"

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

body = f"""Dear Stakeholders,

This is an automated alert to inform you that the following devices have been identified as compromised during the recent network scan:

Device Name: PC2
IP Address: 192.168.20.101
service: DNS
Last Checked: {timestamp}

Device Name: PC3
IP Address: 192.168.30.101
service: DNS
Last Checked: {timestamp}

Device Name: SVR1
IP Address: 192.168.20.210
service: DNS
Last Checked: {timestamp}

Device Name: SVR2
IP Address: 192.168.30.210
service: DNS
Last Checked: {timestamp}

Immediate investigation and remediation are recommended to prevent further impact.

If you have any questions or require additional information, please contact the IT support team.

Best regards,
Network Monitoring System
"""

msg.set_content(body)

targets = [("127.0.0.1", 1025), ("smtp.d522.wgu.internal", 1025)]
sent = False

for host, port in targets:
    try:
        smtp = smtplib.SMTP(host, port, timeout=3)
        smtp.send_message(msg)
        smtp.quit()
        print(f"Incident email sent successfully via {host}:{port}.")
        sent = True
        break
    except Exception as e:
        continue

if not sent:
    print("Email failed: could not connect to local or lab SMTP listener.")

