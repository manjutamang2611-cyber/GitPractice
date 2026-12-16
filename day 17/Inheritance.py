# Inheritance: super class and sub class, parent and child class, base and derived class
# child class can access the attributes and methods of parent class
# child class can have its own unique attributes and methods
# child class can overwrite the existing methods of parent class

class car:
    brand = None
    color = None
    model = None
    
    def get_info(self, brand, color, model):
        self.brand = brand
        self.color = color
        self.model = model
        
    def show_info(self):
        print(f"Brand: {self.brand}, Color: {self.color}, Model: {self.model}")
        
class EV(car):       # class child_class(Parent class)
    speed = None
    def get_speed(self, speed):
        self.speed = speed
        
    # def show_info(self):
        # print(f"Brand: {self.brand}, Color: {self.color}, Model: {self.model}, Speed: {self.speed}")
        super().show_info()     # super calls parents class
        print(f"speed: {self.speed}")

ev1 = EV()
ev1.get_info("EV", 'white', 'ev')
ev1.get_speed("120km/hr")
ev1.show_info()
# print(ev1.speed)

