# Find First Non- Repeated Character
input_string = "teeth"

for char in input_string:
    # print(char)
    if input_string.count(char) == 1:
        print("character is = ",char)
        break
