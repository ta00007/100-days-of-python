# calc = """ _____________________
# |  _________________  |
# | | type         0. | |
# | |_________________| |
# |  ___ ___ ___   ___  |
# | | 7 | 8 | 9 | | + | |
# | |___|___|___| |___| |
# | | 4 | 5 | 6 | | - | |
# | |___|___|___| |___| |
# | | 1 | 2 | 3 | | x | |
# | |___|___|___| |___| |
# | | . | 0 | = | | / | |
# | |___|___|___| |___| |
# |_____________________|"""
# print(calc)
# def add(a,b):
#     return a + b
# def sub(a,b):
#     return a - b
# def mul(a,b):
#     return a * b
# def div(a,b):
#     if b == 0:
#         return "Error: Division by zero"
#     return a / b

# a = float(input("Enter the first number: "))
# operation = input("Enter the operation \n + \n - \n x \n / \n: ")
# b = float(input("Enter the second number: "))
# if operation == "+":
#     result = add(a,b)
# elif operation == "-":
#     result = sub(a,b)
# elif operation == "x":
#     result = mul(a,b)
# elif operation == "/":
#     result = div(a,b)
# else:    result = "Invalid operation"
# print("Result: of  {} {} {} = {}".format(a, operation, b, result))
# def is_leap_year(year):
#     # Write your code here. 
#     # Don't change the function name.
#     if year % 4 == 0:
#         if year % 100 == 0:
#             if year % 400 == 0:
#                 return True
#             else:
#                 return False
#         else:
#             return True
#     else:
#         return False
# a = int(input("Enter a year: "))
# if is_leap_year(a):
#     print("Leap year.")
# else:    print("Not leap year.")

def outer_function(a, b):
    def inner_function(c, d):
        return c + d
    return inner_function(a, b)
 
result = outer_function(5, 10)
print(result)





