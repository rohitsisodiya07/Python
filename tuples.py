tea = ("Green","Ginger","Masala")
print(tea)
print(tea[0])
print(tea[-1])
print(len(tea))
more_tea = ("Black","Herbal")
all_tea = tea + more_tea
print(all_tea)
if "Green" in all_tea:
    print("You have Green Tea")
print(all_tea.count("Green"))
print(type(all_tea))

       