# function: a block of code/ lines of code is assigned, has specific task
# function_name = block of code/lines of codes
# code reusable: code can be used once and written multiple times
# large program can be divided into smaller, manageable
# functions make code easier to read and understand

# parameter passing
# return value: function can return a result

# syntax
# def function_name():
#     block of codes
#     statement1
#     statement2

# function_name()      # function call
    
# create and addition function
a = 10
b = 5

def sum():   # function define
    print(a + b)
    
sum()     # function call
print("After sum function")
sum()

sum()

# create a function to subtract two numbers

def subtract():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a - b)

subtract()

subtract()

# create a function: get user details: username, age, contact details,.... print out user introduction

def user_details():
    username = input("Enter your name: ")
    age = int(input("Enter your age: "))
    contact = input("Enter your contact number: ")
    address = input("Enter your address: ")

    print("User Introduction")
    print("Hello! My name is", username + ".")
    print("I am", age, "years old.")
    print("My contact number is", contact + ".")
    print("I live in", address + ".")

# function call
user_details()

# parameter: variables that is used to pass information to a function, variables that are defined in the function definition
# Argument: variables that are define in function call, they are used to pass information/data to parameter

def sum(a, b):   # function define, a and b are termed parameters
    print(a + b)
    print("Inside sum function")
    
sum(5, 10)       # function call, variable, 5 and 10 are argument
x,y = 40,20
sum(x,y)

# Types of argument:
# Positional argument: paraemeter accepts the arguments in the sequence they are provide. eg. first para get first argmt, 2nd para get 2nd argmt
def sum(a,b,c,d,e):   # function define, a and b are termed parameters
    print(a,b,c,d,e)
    print("Inside sum function")
    
sum(5,10,15,20,25)       # function call, variable, 5 and 10 are arguments
# x,y = 40,20
# sum(x,y)

# Keyword argument: during function call datas are directly assigned to the parameters
def user(name, age, address, contact):
    print("Name:",name)
    print("Age:",age)
    print("Address:",address)
    print("Contact:",contact)
    
user(age='23',name="Manju",contact="47623476238",address='ktm')

# Default argument: Default data are assigned to parameters, they are used when no argument is sent to the parameter
def user(name='D name', age='20', address='ktm', contact='91271892189'):
    print("Name:",name)
    print("Age:",age)
    print("Address:",address)
    print("Contact:",contact)
    
user()
user(age='23',name="Manju",contact="47623476238",address='ktm')

a = 10      # global variable: can be used anywhere inside this program/file
b = 10
# req: change global variable a value into 60
def sum(b):   # function define, a and b are termed parameters
    b = 50      # local variable: defined inside the function, can be used only inside this function
    global a
    a += 50
    print(a,b)
    print("Inside sum function")
    
print(a,b)
sum()

# todo: implement function in calculator
# get data from user num1, num2, op
# use parameter, argument: num1, num2, op
# use while loop as well
# use exception handling