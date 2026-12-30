# Variables = A container for a value (string, integer, float, boolean)
#             A variable behaves as if it was the value it contains

# Strings

first_name = "Aryan"
food = "pizza"
email = "aryansstudymaterial@gmail.com"

print(first_name)
print("My name is", first_name)
print(f"My name is {first_name}") # used f-string
print(f"My favourite food is {food}!")
print(f"My email is {email}")

# Integers 

age = 18
quantity = 3
num_of_students = 95

print(f"My age is {age}")
print(f"I want {quantity} pizzas!")
print(f"There are {num_of_students} students in the class")

# Float

price = 999.99
gpa = 9.05
distance = 4.8

print(f"The price of the t-shirt is ₹{price}")
print(f"I got {gpa} gpa in my SEM-1!")
print(f"I walk {distance}km")

# Boolean

is_student = True
for_sale = False
is_online = True

if is_student:
    print("Is a student!")
else:
    print("Not a student!")

if for_sale:
    print("It is for sale!")
else:
    print("Not for sale!")

if is_online:
    print("You are online!")
else:
    print("You are offline!")