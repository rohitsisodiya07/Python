class Car:
    def __init__(self,brand_name,model_name):
        self.brand = brand_name
        self.model = model_name
    def get_fullName(self):
        return f"{self.brand} {self.model}"
    
my_obj  = Car("Toyota","Sedan")
print(my_obj.brand)
print(my_obj.model)
print(my_obj.get_fullName())

my_newCar = Car("Tata","Safari")
print(my_newCar.brand)
print(my_newCar.model)

