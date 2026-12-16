# if else statement: any operator whose output is in Boolean datatype can be used as condition
# if condition = true, the if block is executed
# elif condition = true, then elif is executed
# else, executed when all the above condition are true


# if the condition is true statements are executed
# the lines with indentation after if condition can be termed as if block
# if the given condition is true then then if block is executed
# can have multiple elif block

# if condition is not true, statements are not executed
# if all the given conditions are false then else block is executed automaticallt.
# else block doesnot take conditions
# a if block takes a single else block and multiple elif blocks

# syntax:
# if condition:
#   statements
# elif condition:
#   statements
# elif condition:
#   statements
# else condition

a = 1
b = 5

if a > b:
    print("A is greater.")
elif a == b:
    print("A and B are equal.")
else:
    print("B is greater.")
    
# simple calculator:

# get two numbers from user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# get operator from user
operator = input("Enter operator (+, -, *, /): ")

# perform calculation
if operator == "+":
    print(a + b)

elif operator == "-":
    print(a - b)

elif operator == "*":
    print(a * b)

elif operator == "/":
    if b != 0:
        print(a / b)
    else:
        print("Error")

else:
    print("Invalid operator.")

