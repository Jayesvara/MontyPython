r=20
s=0
while r>0:
    n=int(input())
    if n==0:
        break
    elif n<0 or n>r:
        continue
    else:
        s+=n
        r-=n
print("Sold:",s)
print("Remaining:",r)