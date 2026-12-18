n = int(input())

prev = int(input())
current_streak = 1
longest_streak = 1

for _ in range(n - 1):
    reading = int(input())
    
    if reading > prev:
        current_streak += 1
        if current_streak > longest_streak:
            longest_streak = current_streak
    else:
        current_streak = 1
        
    prev = reading

print(f"Longest streak = {longest_streak}")
