my_dict = {'Name': 'Rohit', 'Surname':'Sisodiya', 'Age':'20'}
# print(my_dict)
# print(my_dict["Name"])
# print(my_dict.get("Surname"))
my_dict["Age"]= "21"
# print(my_dict)
# for data in my_dict:
#     print(data,my_dict[data])
# for key,value in my_dict.items():
#     print(key,value)

# if'Name' in my_dict:
#     print("Name Available")
# print(len(my_dict))
# my_dict['City'] = 'Jaipur'
# print(my_dict)
# print(my_dict.pop('Age'))
# print(my_dict)
# my_dict.popitem()
# print(my_dict)
# print(my_dict)
# del my_dict['Surname']
# print(my_dict)
my_details = {
    'Name':{ 'First Name':'Rohit','Last Name':'Sisodiya'},
    'Address':{'State':'Rajasthan','City':'Jaipur'}
}
print(my_details)
print(my_details['Name'])
print(my_details['Name']['First Name'])
square_num = {x:x**2 for x in range(10)}
cube_num = {y:y**3 for y in range(10)}
print(square_num)
print(cube_num)

keys ={"Masala","Green","Black"}
default_value = "Delicious"
new_dict = dict.fromkeys(keys,default_value)
print(new_dict)