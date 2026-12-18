goal = int(input())
days = int(input())

balance = 0
days_used = 0

for _ in range(days):
    deposit = int(input())
    balance += deposit
    days_used += 1
    
    if balance >= goal:
        break

if balance >= goal:
    print(f"Days used = {days_used}, Balance = {balance}, Goal reached")
else:
    print(f"Days used = {days_used}, Balance = {balance}, Goal not reached")
