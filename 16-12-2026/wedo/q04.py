list1=[70,-1,90,70,101,85]
list2=sorted(list1)
for i in list2:
    if i<0:
        print("Invalid")
    if i>0:
        print("The winner is",list2[-1])
        print("The runner up is",list2[-2])
print(list2)