'''5	Creating a List
Compare attendance over two rounds
Problem Statement:

Problem Statement
Compare two attendance lists. Report everyone in either list once, first-round-only names, and second-round-only names in encounter order.

Requirements
Plan your approach, write your own program and verify the result.

Input
First [Asha, Bala, Asha]; second [Bala, Chitra].

Output
Display the result with the labels shown below.

Constraints
Use list operations and comparisons. Treat matching names as exact.	Hard
'''

'''first=["jay","naveen"]
second=["manju","nishant"]
a=set(first)
b=set(second)
print (a)
print (b)
print(a-b)
print(b-a)'''





first = ["Asha", "Bala", "Asha"]
second = ["Bala", "Chitra"]

everyone = []
for name in first + second:
    if name not in everyone:
        everyone.append(name)

first_only = []
for name in first:
    if name not in second and name not in first_only:
        first_only.append(name)

second_only = []
for name in second:
    if name not in first and name not in second_only:
        second_only.append(name)

print("Everyone in either list:", everyone)
print("First-round-only names:", first_only)
print("Second-round-only names:", second_only)
