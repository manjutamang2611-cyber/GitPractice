# Calculator using Function, While Loop and Exception Handling

def calculator(num1, num2, op):
    if op == "+":
        print("Result:", num1 + num2)

    elif op == "-":
        print("Result:", num1 - num2)

    elif op == "*":
        print("Result:", num1 * num2)

    elif op == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero.")

    else:
        print("Invalid operator.")


while True:
    try:
        
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        op = input("Enter operator (+, -, *, /): ")

        calculator(num1, num2, op)

    except ValueError:
        print("Please enter valid numbers.")

    choice = input("Do you want to continue? (yes/no): ")

    if choice.lower() != "yes":
        print("Calculator Closed.")
        break

# return: ends the function, return the data from function in the line of function call 
# req: add two numbers using sum function then multiply the sum with 3,4
def sum(a,b):
    c = a + b
    return c

x = sum(10,5)
print(x*3)
print(x*4)