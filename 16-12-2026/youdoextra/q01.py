n=int(input())
a=0
r=0
z=0
ta=0
tr=0
for i in range(n):
    x=int(input())
    if x>0:
        a+=1
        ta+=x
    elif x<0:
        r+=1
        tr+=-x
    else:
        z+=1
print("Counts:",a,"added,",r,"removed,",z,"zero.")
print("Totals:",ta,"added,",tr,"removed.")