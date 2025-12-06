#Check Item Ptesent in List and print unique item
my_list = ["apple","banana","mango","grapes","apple"]
unique_item = set()
for item in my_list:
    if item in my_list:
        print("Duplicate",item)
        break
    unique_item.add(item)
