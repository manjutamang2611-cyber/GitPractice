# create a class User: with attribute: name, age, contact, address
# methods: info(): that has 4 parameter: name, age, contact, address and print out the introduction
# print out each attributes and run method

class user:
    name = ""
    age = 0
    contact = ""
    address = ""
    def info(self, name, age, contact, address):
        self.name = name
        self.age = age
        self.contact = contact
        self.address = address
        print("User Introduction")
        print("Name:", self.name)  # self is used to call attribute methods
        print("Age:", self.age)
        print("Contact:", self.contact)
        print("Address:", self.address)
u1 = user()
print(u1.name)
print(u1.age)
print(u1.contact)
print(u1.address)
u1.info("Manju Tamang", 21, "9812345678", "Kathmandu")