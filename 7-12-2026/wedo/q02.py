'''N=3
for i in range(1,N+1):
    for j in range(1,i+1):
        if i==j:
            continue
            print(' ', end=" ")
        else:
            print('v', end=" ")'''


n=3
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==j:
            continue
        print("(",i,",",j,")")