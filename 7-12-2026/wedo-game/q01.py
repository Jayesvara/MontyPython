'''for i in range(30):
    for j in range(80):
        if i == 0 or i == 24 or i == 29:
            print("-", end="")
        elif j == 0 or j == 79 or j == 40:
            print("|", end="")
        else:
            print(" ", end="")
    print()'''


for i in range(30):
    for j in range(100):
        if i == 0 or i == 29:
            print("-", end="")
        elif j == 0 or j == 50 or j == 99:
            print("|", end="")
        else:
            print(" ", end="")
    print()