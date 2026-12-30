# Python concession stand

menu = {"pizza": 200,
        "nachos": 150,
        "popcorn": 120,
        "fries": 180,
        "chips": 50,
        "cookies": 80,
        "soda": 25,
        "lemonade": 45}

cart = []
total = 0

print("--------MENU--------")

for key, value in menu.items():
    print(f"{key:10}: ₹{value:.2f}")

print("--------------------")

while True:
    food = input("Select an item from menu (q to quit) : ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

print("--------YOUR CART--------")

for food in cart:
    total += menu.get(food)
    print(food)

print()
print(f"Total is ₹{total:.2f}")