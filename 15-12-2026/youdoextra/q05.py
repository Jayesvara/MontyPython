n = int(input())
max_count = 0
most_digit = 0
for i in range(10):
    temp = n
    count = 0
    while temp > 0:
        digit = temp % 10
        if digit == i:
            count = count + 1
        temp = temp // 10

    if n == 0 and i == 0:
        count = 1

    if count > max_count:
        max_count = count
        most_digit = i

print("Digit =", most_digit)
print("Occurrences =", max_count)