# default arguments = A default value for certain parameters 
#                     default is used when that argument is omitted 
#                     make your funtions more flexible, reduces number of arguments
#                     1. positional, 2. DEFAULT, 3. keyboard, 4. arbitrary

#def net_price(list_price, discount = 0, tax = 0.05):
#    return list_price * (1 - discount) * (1 + tax)

#print(net_price(5000))

#print(net_price(5000, 0.1))
#print(net_price(5000, 0.1, 0))

import time

def count(end, start = 0):
    for x in range(start, end + 1):
        print(x)
        time.sleep(1)
    print("Done!")

count(5, 2)

