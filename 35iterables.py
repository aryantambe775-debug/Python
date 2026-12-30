# Iterables = An object/collection that can return its elements one at a time,
#             allowing it to be iterated over in a loop

numbers = [1, 2, 3, 4, 5]

for number in numbers: # reversed(numbers)
    print(number, end=" ")

numbers = (1, 2, 3, 4, 5)

print()

for number in numbers: # reversed(numbers)
    print(number, end=" ")

print()

fruits = {"apple", "orange", "banana", "coconut"}

for fruit in fruits: # sets cannot be reversed
    print(fruit, end=" ")

print()

name = "Aryan Tambe"

for character in name:
    print(character, end=" ")

print()

my_dictionay = {"A": 1, "B": 2, "C": 3}

for key, value in my_dictionay.items():
    print(f"{key}: {value}")

    