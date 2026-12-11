temperature=float(input("Enter a temperature: "))
if temperature<20:
    print("Cool")
elif temperature<=20 and temperature<=26:
    print("Inclusive")
elif temperature>26:
    print("Warm")