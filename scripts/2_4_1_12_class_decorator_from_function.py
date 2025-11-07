def object_counter(class_):
    class_.__getattr__orig = class_.__getattribute__

    def new_getattr(self, name):
        if name == "mileage":
            print("We noticed that the mileage attribute was read")
        return class_.__getattr__orig(self, name)

    class_.__getattribute__ = new_getattr
    return class_


@object_counter
class Car:
    def __init__(self, vin):
        self.mileage = 0
        self.vin = vin


if __name__ == "__main__":
    car = Car("ABC123")
    print("The mileage is", car.mileage)
    print("The VIN is", car.vin)
