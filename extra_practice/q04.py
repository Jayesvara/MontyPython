integer = 99
count = 0
temp=integer

if temp == 0:
    count = 1
else:
    while temp > 0:
        count += 1
        temp //= 10

print("the total number of digits is", count)
