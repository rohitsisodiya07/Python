# Print Positive Number From Given List
numbers = [1,-5,5,6,7,-2,-5,-7,-22,3]
positive_number_count = 0
for num in numbers:
    if num > 0:
        positive_number_count += 1
print("Total Posive Numbers from Given List = ",positive_number_count)
