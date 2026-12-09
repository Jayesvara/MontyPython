start = int(input("Start: "))
end = int(input("End: "))
primes = ""
prime_sum = 0
for num in range(start, end + 1):
    if num < 2:
        continue
    is_prime = True
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            is_prime = False
            break           
    if is_prime:
        primes += str(num) + " "
        prime_sum += num
print("Primes", primes.strip())
print("Sum", prime_sum)
