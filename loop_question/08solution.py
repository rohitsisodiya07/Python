#Check Prime Number
number = int(input("Enter Nummber = "))
is_prime = True

if number > 1:
    for i in range(2,number):
        if(number % i) == 0:
            print("Not a Prime Number")
            is_prime = False
            break
print(is_prime)     
    

