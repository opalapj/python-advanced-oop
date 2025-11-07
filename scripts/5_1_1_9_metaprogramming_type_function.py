def greetings(self):
    print(
        "Just a greeting function, but it could be something more serious like a check sum"
    )


class Animal:
    def feed(self):
        print("It is feeding time!")


class MyMeta(type):
    def __new__(mcs, name, bases, dictionary):
        if "greetings" not in dictionary:
            dictionary["greetings"] = greetings
        obj = super().__new__(mcs, name, bases, dictionary)
        return obj


#  creating class with name = MyClass1, bases = Animal and dictionary = x, __init__
#  during creation by MyMeta metaclass greeting method is added
class MyClass1(Animal, metaclass=MyMeta):
    x = 2

    def __init__(self, eks):
        self.x = eks


class MyClass2(metaclass=MyMeta):
    def greetings(self):
        print("We are ready to greet you!")


myobj1 = MyClass1(3)
myobj1.greetings()
myobj2 = MyClass2()
myobj2.greetings()
