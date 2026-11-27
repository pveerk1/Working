import csv

with open("network_devices.csv", "r") as file:
    reader = csv.DictReader(file)

    print("Network Devices:")

    for row in reader:
        print(row["Device Name"])
