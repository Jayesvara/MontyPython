side1=int(input("Enter the length of side 1: "))
side2=int(input("Enter the length of side 2: "))
side3=int(input("Enter the length of side 3: "))
if side1+side2>side3 and side1+side3>side2 and side2+side3>side1:
    print("The lengths can form a triangle.")
else:
    print("The lengths cannot form a triangle.")