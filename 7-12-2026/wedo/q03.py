n=int(input("Enter the numbers"))
count=0
total=0
while True:
    if n<=0:
        break
    total+=n
    count+=1
print("accepted")
print("count of numbers:",count)
print("sum of numbers:",total)