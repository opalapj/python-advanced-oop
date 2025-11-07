import copy


class Delicacy:
    def __init__(self, name, price, weight):
        self.name = name
        self.price = price
        self.weight = weight

    def __str__(self):
        return "{} with price {} and weight {}".format(
            self.name, self.price, self.weight
        )


warehouse = list()
warehouse.append(Delicacy("Lolly Pop", 0.4, 133))
warehouse.append(Delicacy("Licorice", 0.1, 251))
warehouse.append(Delicacy("Chocolate", 1, 601))
warehouse.append(Delicacy("Sours", 0.01, 513))
warehouse.append(Delicacy("Hard candies", 0.3, 433))

print("Source list of candies")
for sweet in warehouse:
    print(sweet)

warehouse_modified = copy.deepcopy(warehouse)
# print(warehouse is warehouse_modified)
# print(id(warehouse) == id(warehouse_modified))

for sweet in warehouse_modified:
    if sweet.weight > 300:
        sweet.price *= 0.8

print("*" * 20)
for sweet in warehouse_modified:
    print(sweet)
