import json

devices = [
    ("PC2", "192.168.20.101"),
    ("PC3", "192.168.30.101"),
    ("SVR1", "192.168.20.210"),
    ("SVR2", "192.168.30.210")
]

for device, ip in devices:

    ticket = {
        "device": device,
        "ip_address": ip,
        "issue": "Unauthorized DNS Server",
        "dns_server": "203.0.113.10",
        "status": "Open"
    }

    print("Ticket Created")
    print(json.dumps(ticket, indent=4))
    print("-" * 40)
