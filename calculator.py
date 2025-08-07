operator = (input("Enter an operator (+ - * / % // **) "))

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))


if operator == "+":
    first_result = print(num1 + num2)
    print(first_result)
elif operator == "-":
    second_result = print(num1 - num2)
    print(second_result)
elif operator == "*":
    third_result = print(num1 * num2)
    print(third_result)
elif operator == "/":
    fourth_result = print(num1 / num2)
    print(fourth_result)
elif operator == "%":
    fifth_result = print(num1 % num2)
    print(fifth_result)
elif operator == "//":
    sixth_result = print(num1 // num2)
    print(sixth_result)
elif operator == "**":
    seventh_result = print(num1 ** num2)
    print(seventh_result)
else:
    print("Invalid operator")
# calculator.py
