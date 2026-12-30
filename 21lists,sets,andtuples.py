# collection = single "variable" used to store multiple values
#    List    = [] ordered and changeable. Duplicates OK
#    Set     = {} unodered and immutable, but ADD/Remove OK. NO duplicates
#    Tuple   = () ordered and unchangeable. Duplicates OK. FASTER

# List

fruits = ["apple", "banana", "coconut", "orange"]
#fruits[0] = "pineapple"

print(fruits[2])
print(fruits[:3])
print(fruits[1:3])

for fruit in fruits:
    print(fruit)

#print(dir(fruits))
#print(help(fruits))

print(len(fruits))
print("apple" in fruits)
print("pineapple" in fruits)

fruits.append("pineapple")
print(fruits)

fruits.remove("apple")
print(fruits)

fruits.insert(0, "starfruit")
print(fruits)

fruits.sort()
print(fruits)

fruits.reverse()
print(fruits)

#fruits.clear()
print(fruits)

print(fruits.count("banana"))
print(fruits.index("coconut"))

# Set

fruits1 = {"apple", "orange", "banana", "coconut"}

# same as list

#print(fruits1[2])

fruits1.add("pineapple")
print(fruits1)

fruits1.remove("apple")
print(fruits1)

fruits1.pop()
print(fruits1)

fruits1.clear()
print(fruits1)

# Tuple

fruits2 = ("apple", "orange", "banana", "coconut")

print(fruits2)

print(fruits2.index("apple"))

fruits2.count("coconut")
print(fruits2)

