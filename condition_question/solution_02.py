num = int(input("Enter Your Age ="))
day = "Wednesday"

price = 12 if num >=18 else 8
if (day == "Wednesday"):
    price -= 2
print("The Price of Your Ticket = $",price)
