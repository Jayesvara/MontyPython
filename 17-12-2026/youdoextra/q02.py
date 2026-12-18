goal = int(input())
days = int(input())

balance = 0
days_used = 0

for i in range(days):
    deposit = int(input())
    balance = balance + deposit
    days_used = days_used + 1
    
    if balance >= goal:
        break

if balance >= goal:
    print("Days used =", days_used, "Balance =", balance, "Goal reached")
else:
    print("Days used =", days_used, "Balance =", balance, "Goal not reached")
