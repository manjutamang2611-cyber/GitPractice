# Encapsulation: bind block of code in a single unit, data hiding: makes data private-> restrict the access of attributes and methods directly from object
# '__' is used to define a private attributes and methods
# '__' is followed by attributes and methods name
class User:
    __username = None
    __password = None
    
    def get_info(self, username, password):
        self.__username = username
        self.__password = password
        
    def show_details(self):
        print(f"""Username: {self.__username}
password: {self.__password}""")
        
    def display(self):
        return self.show_details()
        
u1 = User()
u1.get_info("Ram", 'ram123')
# print(u1.__username)
# print(u1.__password)
u1.show_details()