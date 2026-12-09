for i in range(30):
    for j in range(100):

        if i == 0 or i == 29:
            if j == 0 or j == 99:
                print("+", end="")
            else:
                print("-", end="")

        elif j == 0 or j == 71 or j == 84 or j == 99:
            print("|", end="")

        elif i == 1:
            if 1 <= j <= 5:
                print("Board"[j-1], end="")
            elif 72 <= j <= 76:
                print("Jumps"[j-72], end="")
            elif 85 <= j <= 94:
                print("Game info"[j-85], end="")
            else:
                print(" ", end="")

        elif i == 2:
            print("-", end="")

        else:
            print(" ", end="")

    print()