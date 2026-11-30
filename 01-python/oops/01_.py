class Car:
    
    total_car = 0
    
    def __init__(self,brand,model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1
    
    def get_brand(self):
        return self.__brand + " !"    
        
    def fuel_type(self):
        return "Petrol  or Diesel"    
    
    @staticmethod # decorators
    def general_desc():
        return "Cars are means of transport"
    
    @property
    def model(self):
        return self.__model
        
    def fullName(self):
        return f"{self.__brand} {self.__model}"    

my_car = Car("Toyota","Corolla")

# print(my_car.__brand)
# print(my_car.fullName())

my_new_car = Car("Tata","Safari")
# my_car.model = "City"
# print(my_car.model)

# print(my_new_car.model)
# print(my_new_car.fuel_type())
# print(Car.total_car)
# print(Car.general_desc())
class ElectricCar(Car):
    def __init__(self, brand, model  ,battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size
    
    def fuel_type(self):
        return "Charging"       
my_tesla = ElectricCar("Telsa","Model S","85KWH")

# print(isinstance(my_tesla,Car))
# print(isinstance(my_tesla,ElectricCar))

# print(my_tesla.model)
# print(my_tesla.fullName())
# print(my_tesla.get_brand())
# print(my_tesla.fuel_type())


class Battery:
    def battery_info(self):
        return "This is battery"

class Engine:
   def engine_info(self):
       return "This is engine"

class ElectricCarTwo(Battery,Engine,Car):
    pass

my_new_tesla = ElectricCarTwo("Tesla","Model S")
print(my_new_tesla.battery_info())
print(my_new_tesla.engine_info())