
print("================================")
print("       IP ADDRESS CHECKER")
print("================================")
ip_address = input("Enter an IPv4 address: ")
ip_parts = ip_address.split(".")
valid_ip = True

if len(ip_parts) != 4:
    valid_ip = False
else:
    for part in ip_parts:
        if not part.isdigit():
            valid_ip = False
            break
        number = int(part)
        if number < 0 or number > 255:
            valid_ip = False
            break
print("--------------------------------")
if valid_ip:
    print("Valid IPv4 address!")
else:
    print("Invalid IPv4 address!")
print("--------------------------------")
print("IP ADDRESS CHECK COMPLETE")

