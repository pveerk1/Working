import json

devices = [
    ("PC2", "192.168.20.101"),
    ("PC3", "192.168.30.101"),
    ("SVR1", "192.168.20.210"),
    ("SVR2", "192.168.30.210")
]

for device, ip in devices:

    print(f"Creating ticket for {device}")

    response = {
        "status": "success",
        "ticket_id": f"TKT-{device}",
        "device": device
    }

    print(json.dumps(response, indent=4))
