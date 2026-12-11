valid_operators = ['+', '-', '*', '/', '%']
operator = input().strip()

if operator not in valid_operators:
    print("Invalid operator")
else:
    num1 = int(input())
    num2 = int(input())

    if operator in ['/', '%'] and num2 == 0:
        print("Cannot divide by zero")
    else:
        if operator == '+':
            print(num1 + num2)
        elif operator == '-':
            print(num1 - num2)
        elif operator == '*':
            print(num1 * num2)
        elif operator == '/':
            print(num1 // num2)
        elif operator == '%':
            print(num1 % num2)
