class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

class Battery:
    def battery_info(self):
        return "This is the Information of Battery"
    
class Engine:
    def engine_info(self):
        return "This is the Engine Information"
    
class Electric(Car,Battery,Engine):
    pass

my_obj = Electric("Tata","Nexon")
print(my_obj.battery_info())
print(my_obj.engine_info())