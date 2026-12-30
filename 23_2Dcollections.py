
fruits =     ["apple", "orange", "banana", "coconut"]
vegetables = ["celery", "carrot", "potatoes"]
meats =      ["chicken", "fish", "turkey"]

groceries = [fruits, vegetables, meats]

print(groceries)
print(groceries[1])
print(groceries[2][1])

for collection in groceries:
    for food in collection:
        print(food, end=" ")
    print()

