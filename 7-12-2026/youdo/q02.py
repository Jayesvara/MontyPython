width = 100
height = 30

for i in range(width):
    print("-", end="")
print()

for i in range(height - 2):
    print("|", end="")

    for j in range(width - 2):
        print(" ", end="")

    print("|")

for i in range(width):
    print("-", end="")
print()