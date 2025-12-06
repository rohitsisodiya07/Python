# Sum of Even Numbers from Given N Numbers
number = int(input("Enter Number ="))
sum_even = 0
for num in range(1,number+1):
    if (num % 2 == 0):
        sum_even = sum_even + num
        num += 1
print(sum_even)