ip_address = input("Enter IP address: ")

parts = ip_address.split('.')
if len(parts) == 3 + 1 and all(part.isdigit() and 0 <= int(part) <= 255 for part in parts):
    second_octet = int(parts[1])
    if ip_address.startswith("10.") or ip_address.startswith("192.168.") or (ip_address.startswith("172.") and 16 <= second_octet <= 31):
        print("Private IP")
    else:
        print("Public IP")
else:
    print("Invalid IP address")
