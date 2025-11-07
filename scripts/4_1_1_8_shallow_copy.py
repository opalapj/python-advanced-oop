print("Part 1")
print("Let's make a copy")
a_list = [10, "banana", [997, 123]]
# b_list = a_list[:]  # 1st way to copy list
b_list = a_list.copy()  # 2nd way to copy list
print("a_list contents:", a_list, id(a_list))
print("b_list contents:", b_list, id(b_list))
print("Is it the same object?", a_list is b_list)

print()
print("Part 2")
print("Let's modify b_list[2]")
b_list[2][0] = 112
print("a_list contents:", a_list, id(a_list))
print("b_list contents:", b_list, id(b_list))
print("Is it the same object?", a_list is b_list)
