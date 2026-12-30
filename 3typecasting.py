# Typecasting = The process of converting a variable from one data type to another
#                str(), int(), float(), bool()

name = "Aryan Tambe"
age = 18
gpa = 9.05
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

gpa = int(gpa)
print(gpa)

age1 = float(age)
print(age1)

age = str(age)
print(type(age))
age += "1"
print(age)

name = bool(name)
print(name) 
