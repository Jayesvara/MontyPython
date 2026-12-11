age = int(input())
badge = int(input())

if badge == 1:
    if age >= 18:
        print("Access granted")
    else:
        print("Age requirement not met")
else:
    print("Badge required")
