# OOP: Object Oriented Programming

# class and object
# class - structure, blueprint
# object = real world entities, data create using class

# syntax
# class class_name:
#       attribute: variable
#       methods: function

# c1 = class_name()      class call, c1 ia an object

class House:
    floor = 3   # attribute
    window = 6
    door = 5
    room = 3
    
    def info(self, name, age):     # method, self takes object as an argument
        print("This function prints information.")
    
h1 = House()    #h1 is object
print(h1.floor)     # use object to interact with attributes and methods of the object class
print(h1.window)
print(h1.door)
print(h1.room)
h1.info("manju",22)       # object is an argument in a method


# h2 = House()
# h2.floor = 2
# print(h2.floor)     # use object to interact with attributes and methods of the object class
# print(h2.window)
# print(h2.door)
# print(h2.room)

# h3 = House()
# print(h3.floor)     # use object to interact with attributes and methods of the object class
# print(h3.window)
# print(h3.door)
# print(h3.room)

# Constructor: method that is automatically called when an object is created
class User:
   def __init__(self, name, age, contact, address):
      print("Constructor calling")
      self.name = name
      self.age = age
      self.contact = contact
      self.address = address
   
   def info(self):               # user1.name
      return f"Hello, my name is {self.name}. I am {self.age} years old. You can contact me at {self.contact}. I live at {self.address}."

   def show_detail(self):          # user1
      a = self.info()      # user1.info
      print(a)

user1 = User("Ram" , 30, '9852634710', 'Kathmandu')       # constructor call
# user1.get_info("Ram" , 30, '9852634710', 'Kathmandu')
user1.show_detail()