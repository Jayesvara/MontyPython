ladders = {
    3: 22,
    8: 30,
    28: 84,
    58: 77
}

snakes = {
    17: 7,
    52: 29,
    80: 41,
    99: 54
}

for i in range(9, -1, -1):
    if i % 2 == 1:
        for j in range(10):
            num = i * 10 + 10 - j
            arrow = " "

            if num in ladders:
                arrow = "↑"
            elif num in snakes:
                arrow = "↓"

            print(str(num).rjust(3) + arrow + "   ", end="")
    else:
        for j in range(10):
            num = i * 10 + j + 1
            arrow = " "

            if num in ladders:
                arrow = "↑"
            elif num in snakes:
                arrow = "↓"

            print(str(num).rjust(3) + arrow + "   ", end="")

    print()