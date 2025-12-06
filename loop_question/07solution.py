#Program for Take User Input Until User Number Between 1-10
while True:
    number = int(input("Enter Number = "))
    # if number >= 1 and number <= 10:
    if 1 <= number <= 10:
        print("SORRY! You Enter Number Between 1-10 ")
        break