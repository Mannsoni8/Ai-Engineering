class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def full_name(self):
        return f"{self.brand} {self.model}"


class ElectricCar(Car):

    def __init__(self, brand, model, battery):
        super().__init__(brand, model)
        self.battery = battery


my_car = ElectricCar("Tesla", "Model S", "85 kWh")

print(my_car.full_name())
print(my_car.battery)