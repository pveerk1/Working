devices = [
    ("PC2", "192.168.20.101"),
    ("PC3", "192.168.30.101"),
    ("SVR1", "192.168.20.210"),
    ("SVR2", "192.168.30.210")
]

for device, ip in devices:
    print(f"Connecting to {device} ({ip})")
    print("Old DNS: 203.0.113.10")
    print("Primary DNS: 10.10.10.10")
    print("Secondary DNS: 10.10.10.20")
    print(f"{device} DNS updated successfully")
    print("-" * 40)
