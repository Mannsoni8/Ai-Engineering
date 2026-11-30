class Car:

    def fuel_type(self):
        return "Petrol or Diesel"


class ElectricCar(Car):

    def fuel_type(self):
        return "Electricity"


car1 = Car()
car2 = ElectricCar()

print(car1.fuel_type())
print(car2.fuel_type())