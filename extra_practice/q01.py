'''1.	Even or Odd Counter: Read 10 integers and count the number of even and odd numbers.
2.	Sum of Positive Numbers: Read 10 integers and calculate the sum of positive numbers. Ignore negative numbers.
3.	Multiplication Table: Read an integer and print its multiplication table from 1 to 10.
4.	Count Digits: Read an integer and count the total number of digits.
5.	Sum of Digits: Read an integer and calculate the sum of its digits
'''


even_count=0
odd_count=0
for i in range(10):
    num = int(input("Enter an integer: "))
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers")
print("Odd numbers")