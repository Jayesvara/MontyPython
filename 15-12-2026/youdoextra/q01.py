num = int(input())
big = 0
small = 9

while num > 0:
    digit = num % 10
    if digit > big:
        big = digit
    if digit < small:
        small = digit
    num //= 10

print("Largest digit =", big)
print("Smallest digit =", small)
