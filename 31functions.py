# function = A block of reusable code
#            place () after the function name to invoke it

#def happy_birthday(name, age): # position of parameters does matter 
#    print(f"Happy birthday to {name} !")
#    print(f"You are {age} years old!")
#    print(f"Happy birthday to you!")
#    print()

#happy_birthday("Aryan", 18)
#happy_birthday("Soham", 18)
#happy_birthday("Amaan", 18)

#def display_invoice(username, amount, due_date):
#    print(f"Hello {username}")
#    print(f"Your bill of ₹{amount:.2f} is due : {due_date}")

#display_invoice("Salman", 10000, "31/12/2026")

# return = statement used to end a function
#           and send a result back to the caller

#def add(x, y):
#    z = x + y
#    return z

#def subtract(x, y):
#    z = x - y
#    return z

#def multiply(x, y):
#    z = x * y
#    return z

#def divide(x, y):
#    z = x / y
#    return z

#print(add(1, 2))
#print(subtract(9, 2))
#print(multiply(8, 2))
#print(divide(13, 2))

def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

full_name = create_name("aryan", "tambe")

print(full_name)

