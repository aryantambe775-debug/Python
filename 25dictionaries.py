# dictionary = a collection of {key:value} pairs
#              ordered and changeable. No duplicates

capitals = {"India": "Delhi",
            "USA": "Washington D.C.",
            "China": "Beijing",
            "Japan": "Tokyo"}

#print(dir(capitals))
#print(help(capitals))

print(capitals.get("India"))
print(capitals.get("Russia"))

if capitals.get("Japan"):
    print("That capital exists")
else:
    print("That capital doesn't exist")

capitals.update({"Germany": "Berlin"})

capitals.pop("China")

#capitals.clear()

keys = capitals.keys()

for key in capitals.keys():
    print(key)

values = capitals.values()
for value in capitals.values():
    print(values)

items = capitals.items()
for key, value in capitals.items():
    print(f"{key}: {value}")

