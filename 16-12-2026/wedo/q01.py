arr = [12, 35, 1, 10, 34, 1]
n = 3

length = len(arr)
for i in range(length):
    for j in range(i + 1, length):
        if arr[i] < arr[j]:
            arr[i], arr[j] = arr[j], arr[i]

nth_largest = arr[n - 1]
print(nth_largest)
