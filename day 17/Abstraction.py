# Abstraction: data hiding: not showing complex and unnecessary details to user for easy and understandable user interaction/interface

class Bike:
    key = False
    clutch = False
    acc = False
    gear = False
    
    def start(self):
        self.key = True
        self.clutch = True
        self.acc = True
        self.gear = True
        print("Bike has started.")
        
b1 = Bike()
b1.start()