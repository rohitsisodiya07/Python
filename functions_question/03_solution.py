# def sum_all(*args)://arguments
#     print(args)
#     # for i in args:
#     #     print( i * 2)
#     return sum(args)

# print(sum_all(2,3,5))
# print(sum_all(2,3,5,10))

# +++++++++++++++++++++++++++++++++++++++++++++++++++

# def multi_para(**kwargs)://key value argumrnts
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")

# multi_para(name="Rohit", surname="Sisodiya")
# multi_para(name="Rohit")
# multi_para(name="Rohit", surname="Sisodiya",location="Jaipur")

# ///////////////////////////////////////////////////////////////
# def generate_even(limit):
#     for i in range (2,limit+1,2):
#         yield i

# for num in generate_even(10):
#     print(num)


# ********************************************************************
def recursive_fun(n):
    if n == 0:
        return 1
    else:
        return n * recursive_fun( n - 1 )
    
print(recursive_fun(5))