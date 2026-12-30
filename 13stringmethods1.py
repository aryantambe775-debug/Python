name = input("Enter your full name : ")
phone_number = (input("Enter your phone number : "))

result = len(name)
print(result)

result1 = name.find("y")
print(result1)

result2 = name.rfind("a")
print(result2)

result3 = name.capitalize()
print(result3)

result4 = name.upper()
print(result4)

result5 = name.lower()
print(result5)

result6 = name.isdigit()
print(result6)

result7 = name.isalpha()
print(result7)

result8 = phone_number.count(" ")
print(result8)

result9 = phone_number.replace(" ", "-")
print(result9)
