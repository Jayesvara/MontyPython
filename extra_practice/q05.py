number = 67
total = 0
temp = number
while temp > 0:
    digit = temp % 10
    total += digit
    temp //= 10

print("Sum of digits:", total)
