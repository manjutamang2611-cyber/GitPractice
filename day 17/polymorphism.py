# Polymorphism: poly: multiple, morph: form
# different class with same method name
# output depends on the object through which it is called


# a = 10
# b = 5
# x = 'a'
# y = "apple"

# print(a + b)  # addition
# print(a.__add__(b))
# print(x + y)  # concatenate
# print(x.__add__(y))

# class int:
#     def __add__(self):
#         print out addition of the integers

# print(type(a))
# print(type(x))

class Dog:
    def move(self):
        print("Dog moves with legs.")
        
class Fish:
    def move(self):
        print("Fish moves with fins.")
        
class Bird:
    def move(self):
        print("Bird moves with wings.")
        
d1 = Dog()
f1 = Fish()
b1 = Bird()
        
d1.move()
f1.move()
b1.move()