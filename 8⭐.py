# Python calculator 

operator = input("Enter an operator (+, -, *, /, ) : ")

num1 = float(input("Enter the 1st number : "))
num2 = float(input("Enter the 2nd number : "))

if operator == "+":
    result = num1 + num2
    print(f"The addition is {round(result, 3)}")
elif operator == "-":
    result = num1 - num2
    print(f"The subtraction is {round(result, 3)}")
elif operator == "*":
    result = num1 * num2
    print(f"The multiplication is {round(result, 3)}")
elif operator == "/":
    result = num1 / num2
    print(f"The division is {round(result, 3)}")
else:
    print("Invalid operator!")