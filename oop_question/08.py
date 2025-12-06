class Car:

    total_car = 0
    def __init__(self,brand_name,model_name):
        self.__brand = brand_name
        self.__model = model_name
        Car.total_car += 1

    def get_brand(self):
        return self.__brand + "!"
    
    def get_fullName(self):
        return f"{self.brand} {self.__model}"
    
    def fuel_type(self):
        return "Petrol and Diesel"
    
    @staticmethod #Decorators => Objects Can not Access Static Method 
    def general_description():
        return "Cars are Means of Transport"
    
    @property
    def new_decorator(self):
        return self.__model + "!"
    
class Electric(Car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric Charge"


my_electric = Electric("Tesla","Model M","100kWh")
print(isinstance(my_electric,Electric))
print(isinstance(my_electric,Car))

# print(my_electric.get_fullName())
# print(my_electric.model)
# print(my_electric.get_brand())
# print(my_electric.fuel_type())


my_car = Car("Tata","Safari")
# Car("Tata","Nexon")
# print(Car.total_car)
# print(my_car.general_description())
# print(Car.general_description())

print(my_car.new_decorator)


