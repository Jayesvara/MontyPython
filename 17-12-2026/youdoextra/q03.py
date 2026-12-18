n = int(input())

prev = int(input())
current_streak = 1
longest_streak = 1

for i in range(n - 1):
    reading = int(input())
    
    if reading > prev:
        current_streak = current_streak + 1
        if current_streak > longest_streak:
            longest_streak = current_streak
    else:
        current_streak = 1
        
    prev = reading

print("Longest streak =", longest_streak)
