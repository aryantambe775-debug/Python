# *args    = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-arguments
#            * unpacking operator
#            1. positional, 2. default, 3. keyword, 4. ARBITRARY

#def add(a, b):
#    print(type(args))

#def add(*nums):
#    total = 0
#    for num in nums:
#        total += num
#    return total

#print(add(1, 3, 4, 46, 24))

#def display_name(*args):
#    for arg in args:
#        print(arg, end=" ")

#display_name("Dr.", "Spongebob", "Harold", "Squarepants", "II")

#    print(type(kwargs))

def print_address(**kwargs):
    for key, value in kwargs.items(): # .keys, .values
        print(f"{key}: {value}")

print_address(street="Kalina-Kurla Rd"
              ,apt="101"
              ,city="Mumbai"
              ,state="Maharashtra"
              ,pin="400029")

