class IntegerList(list):

    @staticmethod
    def check_value_type(value):
        if type(value) is not int:
            raise ValueError("Not an integer type")

    def __setitem__(self, index, value):
        IntegerList.check_value_type(value)
        list.__setitem__(self, index, value)

    def __add__(self, other):
        for element in other:
            IntegerList.check_value_type(element)
        return list.__add__(self, other)

    def __iadd__(self, other):
        for element in other:
            IntegerList.check_value_type(element)
        return list.__iadd__(self, other)

    def insert(self, index, value):
        IntegerList.check_value_type(value)
        list.insert(self, index, value)

    def append(self, value):
        IntegerList.check_value_type(value)
        list.append(self, value)

    def extend(self, iterable):
        for element in iterable:
            IntegerList.check_value_type(element)
        list.extend(self, iterable)


int_list = IntegerList()
add_list = IntegerList()
add_list.extend([1, 2, 3])

try:  # append test
    int_list.append(1)
except ValueError as e:
    print(e)

try:  # append test
    int_list.append("8-10")
except ValueError as e:
    print(e)

try:  # extend test
    int_list.extend([997, 3])
except ValueError as e:
    print(e)

try:  # extend test
    int_list.extend([997, "10/11"])
except ValueError as e:
    print(e)

try:  # __setitem__ test
    int_list[2] = 55
except ValueError as e:
    print(e)

try:  # __setitem__ test
    int_list[0] = "10/11"
except ValueError as e:
    print(e)

try:  # insert test
    int_list.insert(1, 4)
except ValueError as e:
    print(e)

try:  # insert test
    int_list.insert(1, "4")
except ValueError as e:
    print(e)

try:  # __iadd__ test
    int_list += [0, 0, 5, 1]
except ValueError as e:
    print(e)

try:  # __iadd__ test
    int_list += [0, 0, "5", 1]
except ValueError as e:
    print(e)

try:  # __add__ test
    int_list_1 = int_list + [
        1,
        3,
        5,
        7,
    ]  # tu nie wiem dlaczego, ale w rezultacie jest type list, a nie IntegerList
except ValueError as e:
    print(e)

try:  # __add__ test
    int_list_2 = int_list + [1, 3, "5", 7]
except ValueError as e:
    print(e)

print("Final result:", int_list)
