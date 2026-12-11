total=0
for i in range(10):
    num = int(input("Enter an integer: "))
    if num > 0:
        total += num
        print("Sum of positive numbers", total)