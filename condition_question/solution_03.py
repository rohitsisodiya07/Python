score = int(input("Enter Your Score ="))

if score <=0 :
    print("Enter Valid Score")
    exit()
if score < 60:
    print("F")
elif score < 70:
    print("D")
elif score < 80:
    print("C")
elif score < 90:
    print("B")
elif score <= 100:
    print("A")
else:
    print("Enter Valid Score")