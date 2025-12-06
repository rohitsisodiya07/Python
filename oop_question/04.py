class Car:
    def __init__(self,brand_name,model_name):
        self.__brand = brand_name
        self.model = model_name
    def get_brand(self):
        return self.__brand + "!"
    def get_fullName(self):
        return f"{self.brand} {self.model}"
class Electric(Car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size


my_electric = Electric("Tesla","Model M","100kWh")
# print(my_electric.get_fullName())
# print(my_electric.model)
print(my_electric.get_brand())

