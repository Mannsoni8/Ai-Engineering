class Car:

    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model

    def get_brand(self):
        return self.__brand


car = Car("Toyota", "Fortuner")

print(car.get_brand())
print(car.model)