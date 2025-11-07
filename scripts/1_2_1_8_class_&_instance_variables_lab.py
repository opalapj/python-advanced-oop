import random


class Order:
    weight = 0
    volume = 0

    def __init__(self, min_weight, max_weight):
        self.weight = random.uniform(min_weight, max_weight)


weight_limit = 300
volume_limit = 1200
min_w = 0.2
max_w = 0.3

while Order.volume < volume_limit:
    apple = Order(min_w, max_w)
    if apple.weight <= weight_limit - Order.weight:
        Order.weight += apple.weight
        Order.volume += 1
    else:
        print("Weight limit was filled! Process is stopping.")
        break
else:
    print("Volume limit was exceeded! Process is stopping.")
print("Total weight:", round(Order.weight, 2), "\nTotal volume:", Order.volume)
