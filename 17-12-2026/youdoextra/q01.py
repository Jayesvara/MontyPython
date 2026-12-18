a = int(input())
b = int(input())

even_sum = 0
odd_sum = 0

for i in range(a, b + 1):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print("Even sum =", even_sum, "Odd sum =", odd_sum)
