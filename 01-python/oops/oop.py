class Car:

    total_car = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1

    def get_brand(self):
        return self.__brand

    def full_name(self):
        return f"{self.__brand} {self.__model}"

    def fuel_type(self):
        return "Petrol or Diesel"

    @staticmethod
    def general_description():
        return "Cars are means of transport"

    @classmethod
    def get_total_cars(cls):
        return cls.total_car

    @property
    def model(self):
        return self.__model


class ElectricCar(Car):

    def __init__(self, brand, model, battery):
        super().__init__(brand, model)
        self.battery = battery

    def fuel_type(self):
        return "Electricity"


car1 = Car("Toyota", "Fortuner")
car2 = ElectricCar("Tesla", "Model S", "85 kWh")

print(car1.full_name())
print(car2.full_name())
print(car2.fuel_type())
print(car2.get_brand())
print(car2.model)
print(Car.get_total_cars())
print(Car.general_description())