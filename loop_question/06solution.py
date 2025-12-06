#Print Factorial of Given Number Using While Loop

number = int(input("Enter Number = "))
factorial = 1
while number > 0:
    # factorial = factorial * number
    factorial *= number
    number -= 1
print("Factorial ofGiven Number is =",factorial)