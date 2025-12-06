#Print Table and Skip 5th iteration
number = int(input("Enter Number = "))
for table in range(1,11):
    if( table == 5):
        continue
    else:
        print(number,"X", table,"=",number*table )
        table += 1