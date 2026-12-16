# # todo:
# # create a class Animal
# # attributes: ears, legs, eyes, name ....
# # method: move, get_info, show: to print out the detail
# # create 3 object with different datas

# # create a class login
# # attributes: username, fullname, email, password
# # methods: get_info, show: except password
# # create 2 objects

# # create a class rectangle
# # attributes: lenght, breadth
# # methods: prameter: calculate the perimeter, area: calculate the area
# # create 2 object

# # create a class circle
# # attributes: redius
# # methods: perimeter: 2 *pi *r, area: pi * r^2

# # ANIMAL CLASS

# class Animal:

#     ears = None
#     legs = None
#     eyes = None
#     name = None

#     def get_info(self, ears, legs, eyes, name):
#         self.ears = ears
#         self.legs = legs
#         self.eyes = eyes
#         self.name = name

#     def show_detail(self):
#         print("Name:", self.name)
#         print("Ears:", self.ears)
#         print("Legs:", self.legs)
#         print("Eyes:", self.eyes)
#         print()

#     def move(self):
#         print(self.name, "is moving.")
# animal1 = Animal()
# animal1.get_info(2, 4, 2, "Dog")
# animal1.show_detail()
# animal1.move()

# # LOGIN CLASS

# class Login:

#     username = None
#     fullname = None
#     email = None
#     password = None

#     def get_info(self, username, fullname, email, password):
#         self.username = username
#         self.fullname = fullname
#         self.email = email
#         self.password = password

#     def show_detail(self):
#         print("Username:", self.username)
#         print("Full Name:", self.fullname)
#         print("Email:", self.email)
#         print()


# user1 = Login()
# user1.get_info("ram123", "Ram Sharma", "ram@gmail.com", "ram123")
# user1.show_detail()

# user2 = Login()
# user2.get_info("sita45", "Sita Rai", "sita@gmail.com", "sita123")
# user2.show_detail()

# # RECTANGLE CLASS

# class Rectangle:

#     length = None
#     breadth = None

#     def get_info(self, length, breadth):
#         self.length = length
#         self.breadth = breadth

#     def perimeter(self):
#         return 2 * (self.length + self.breadth)

#     def area(self):
#         return self.length * self.breadth

#     def show_detail(self):
#         print("Length:", self.length)
#         print("Breadth:", self.breadth)
#         print("Perimeter:", self.perimeter())
#         print("Area:", self.area())
#         print()
# rect1 = Rectangle()
# rect1.get_info(10, 5)
# rect1.show_detail()

# rect2 = Rectangle()
# rect2.get_info(8, 6)
# rect2.show_detail()      

# # CIRCLE CLASS 

# class Circle:

#     radius = None
#     pi = 3.14

#     def get_info(self, radius):
#         self.radius = radius

#     def perimeter(self):
#         return 2 * self.pi * self.radius

#     def area(self):
#         return self.pi * self.radius * self.radius

#     def show_detail(self):
#         print("Radius:", self.radius)
#         print("Perimeter:", self.perimeter())
#         print("Area:", self.area())
#         print()


# circle1 = Circle()
# circle1.get_info(7)
# circle1.show_detail()

# circle2 = Circle()
# circle2.get_info(10)
# circle2.show_detail() 

# # create a class Calculator
# # attribute: num1, num2
# # methods: get_numbers, sum, sub, div, multipy
# # create a  object to get sum, sub, div, multiply for two numbers

# # create an object
# # ask user to input operator(+,-,*,/)
# # now compare the operator given by user and call the respective method of calculator class
# # CALCULATOR CLASS

# class Calculator:

#     num1 = None
#     num2 = None

#     def get_numbers(self, num1, num2):
#         self.num1 = num1
#         self.num2 = num2

#     def sum(self):
#         print("Sum =", self.num1 + self.num2)

#     def sub(self):
#         print("Subtraction =", self.num1 - self.num2)

#     def multiply(self):
#         print("Multiplication =", self.num1 * self.num2)

#     def div(self):
#         if self.num2 == 0:
#             print("Division by zero is not possible.")
#         else:
#             print("Division =", self.num1 / self.num2)


# # CREATE OBJECT 

# cal = Calculator()

# num1 = int(input("Enter First Number: "))
# num2 = int(input("Enter Second Number: "))

# cal.get_numbers(num1, num2)

# operator = input("Enter Operator (+, -, *, /): ")

# if operator == "+":
#     cal.sum()

# elif operator == "-":
#     cal.sub()

# elif operator == "*":
#     cal.multiply()

# elif operator == "/":
#     cal.div()

# else:
#     print("Invalid Operator")

# # create a class Bank
# # attribute: account_number, balance
# # method: deposit, withdraw, display balance
# # create 2 objects

# # class Temperature
# # get data in Fahrenheit
# # convet it into Celsius and print the output
# # BANK CLASS 

# class Bank:

#     account_number = None
#     balance = None

#     def get_info(self, account_number, balance):
#         self.account_number = account_number
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance = self.balance + amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance = self.balance - amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient Balance")

#     def display_balance(self):
#         print("Account Number:", self.account_number)
#         print("Current Balance:", self.balance)
#         print()


# # OBJECT 1 

# user1 = Bank()
# user1.get_info("1001", 5000)

# user1.deposit(2000)
# user1.withdraw(1000)
# user1.display_balance()


# # OBJECT 2 

# user2 = Bank()
# user2.get_info("1002", 10000)

# user2.deposit(500)
# user2.withdraw(3000)
# user2.display_balance()

# TEMPERATURE CLASS

class Temperature:

    fahrenheit = None

    def get_info(self, fahrenheit):
        self.fahrenheit = fahrenheit

    def celsius(self):
        c = (self.fahrenheit - 32) * 5 / 9
        print("Temperature in Celsius =", c)


temp = Temperature()

f = float(input("Enter Temperature in Fahrenheit: "))
temp.get_info(f)
temp.celsius()