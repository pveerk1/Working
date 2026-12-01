print("Device Status and DNS Verification Report")
print("=" * 50)

devices = [
    ("API", "UP", "10.10.10.10", "OK"),
    ("DB", "UP", "10.10.10.10", "OK"),
    ("DNS1", "UP", "10.10.10.10", "OK"),
    ("DNS2", "UP", "10.10.10.20", "OK"),
    ("PC1", "UP", "10.10.10.10", "OK"),
    ("PC2", "UP", "203.0.113.10", "MISCONFIGURED"),
    ("PC3", "UP", "203.0.113.10", "MISCONFIGURED"),
    ("PC4", "UP", "10.10.10.10", "OK"),
    ("SVR1", "UP", "203.0.113.10", "MISCONFIGURED"),
    ("SVR2", "UP", "203.0.113.10", "MISCONFIGURED"),
]

for name, status, dns, result in devices:
    print(f"\n{name}")
    print(f"Status: {status}")
    print(f"DNS Server: {dns}")
    print(f"Result: {result}")

print("\nAffected Devices:")
print("PC2")
print("PC3")
print("SVR1")
print("SVR2")

print("\nUnauthorized DNS Server:")
print("203.0.113.10")
