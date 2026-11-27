print("Device Status Report")
print("--------------------")

devices = [
    "API",
    "DB",
    "DNS1",
    "DNS2",
    "ROUTER1",
    "SMTP",
    "SVR1",
    "SVR2"
]

for device in devices:
    print(f"{device}: DOWN")
