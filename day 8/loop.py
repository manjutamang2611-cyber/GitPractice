# Loop: executing a block of code multiple times

# while loop: conditional statement
# if the given condition is true, while block is executed
# after while block is executed, the while condition is rechecked, 
# if condition is true, block is executed, 
# if condition is false, loop ends
# when the given condition is always true, the state is called infinite loop 


# syntax
# while condition:
#    statements

a = 0
b = 5
while a < b:
    print("Hello")
    a += 1  # a = 1, 2, 3, 4, 5

# Simple Calculator using while loop

while True:
    # Get two numbers from user
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    # Get operator from user
    operator = input("Enter operator (+, -, *, /): ")

    # Perform calculation
    if operator == "+":
        print("Result:", a + b)

    elif operator == "-":
        print("Result:", a - b)

    elif operator == "*":
        print("Result:", a * b)

    elif operator == "/":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Error: Division by zero is not allowed.")

    else:
        print("Invalid operator.")