my_list = []

# .append() is a method that adds an element to the end of the list.
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

my_list.insert(1, 15)   # .insert() adds an element at a specified index.

my_list2 = [50, 60, 70]

# .extend() adds elements from another iterable (like a list) to the end of the list.
my_list.extend(my_list2)

my_list.pop() # .pop() removes the last element of the list and returns it.

my_list.sort()  # .sort() sorts the list in ascending order.

print(my_list)
print(my_list[3]) # Accessing the fourth element of the list.