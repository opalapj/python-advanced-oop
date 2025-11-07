class Dog:
    pass


dog = Dog()
print('"dog" is an object of class named:', dog.__class__.__name__)
print()
print('class "Dog" is an instance of:', Dog.__class__)
print('instance "dog" is an instance of:', dog.__class__)
print()
print('class "Dog" is', Dog.__bases__)
print()
print('class "Dog" attributes:', Dog.__dict__)
print('object "dog" attributes:', dog.__dict__)

# The same information stored in __class__could be retrieved by calling a type() function with one argument:

for element in (1, "a", True):
    print(element, "is", element.__class__, type(element))
