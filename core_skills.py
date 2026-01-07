import random

rand_list = [random.randint(1, 20) for _ in range(10)]
print(rand_list)

# List Comprehension
list_comprehension_below_10 = [num for num in rand_list if num < 10]
print('list comprehension for below 10 : ', list_comprehension_below_10)

# Python filter
list_filter_below_10 = list(filter(lambda num: num < 10, rand_list))
print('list filter for below 10 : ', list_filter_below_10)
