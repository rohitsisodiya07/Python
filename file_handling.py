# First Way
# file = open("rohit.txt",'w')

# try:
#     file.write("Hey! I am Rohit Sisodiya")
# finally:
#     file.close()

# Second Way[no need to close the file]
with open("rohit.txt",'w') as file:
    file.write("Hey! I am Rohit Sisodiya")
