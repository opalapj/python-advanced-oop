from datetime import datetime
from time import sleep


@classmethod
def get_instantiation_time(cls):
    print(datetime.now().strftime("%H:%M:%S"), "in method")
    return cls.instantiation_time


class MyMeta(type):
    print(datetime.now().strftime("%H:%M:%S"), "in MyMeta")
    count = 0
    instantiated_classes = []

    def __new__(mcs, name, bases, dictionary):
        print(datetime.now().strftime("%H:%M:%S"), "in MyMeta __new__")
        timestamp = datetime.now()  # get current time using now() method
        string_timestamp = timestamp.strftime(
            "%Y-%m-%d %H:%M:%S"
        )  # convert timestamp to human-readable string
        dictionary["instantiation_time"] = (
            string_timestamp  # 1st way to add class variable
        )
        dictionary["get_instantiation_time"] = get_instantiation_time
        mcs.count += 1  # 1st way to increment metaclass variable
        # MyMeta.count += 1  # 2nd way to increment metaclass variable
        mcs.instantiated_classes.append(
            str(mcs.count) + ". " + name + " " + string_timestamp
        )  # 1st way...
        # MyMeta.instantiated_classes.append(str(MyMeta.count) + '. ' + name + ' ' + string_timestamp)  # 2nd way...
        obj = super().__new__(mcs, name, bases, dictionary)
        # obj.instantiation_time = string_timestamp  # 2nd way to add class variable
        return obj


classes = []


class Class1:
    print(datetime.now().strftime("%H:%M:%S"), "in Class1")
    pass


classes.append(Class1)
sleep(1)


class Class2(metaclass=MyMeta):
    print(datetime.now().strftime("%H:%M:%S"), "in Class2")
    pass


classes.append(Class2)
sleep(1)


class Class3:
    print(datetime.now().strftime("%H:%M:%S"), "in Class3")
    pass


classes.append(Class3)
sleep(1)


class Class4(metaclass=MyMeta):
    print(datetime.now().strftime("%H:%M:%S"), "in Class4")
    pass


classes.append(Class4)
sleep(1)

my_obj_1 = Class1()
my_obj_2 = Class2()
my_obj_3 = Class3()
my_obj_4 = Class4()

for c in classes:
    try:
        print(
            "Getting instantiation time by class variable: {}".format(
                c.instantiation_time
            )
        )
        print(
            "Getting instantiation time by class method: {}".format(
                c.get_instantiation_time()
            )
        )
    except AttributeError as e:
        print("Lack of attribute")
        pass

print(MyMeta.instantiated_classes)
