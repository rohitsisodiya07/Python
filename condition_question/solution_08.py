password = "rohit@78778"
check = len(password)

if check < 6:
    print("Your Password is Weak")
elif check <= 10:
    print("Your Password is Medium")
else:
    print("Your Password is Strong")