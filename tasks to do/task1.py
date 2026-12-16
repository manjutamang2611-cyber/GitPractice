# 1. API Login
# Create a program that:

# * Asks the user for a username.
# * Asks for a password.
# * If the username is `"admin"` and the password is `"admin123"`, print:
#   Login Successful
  
# * Otherwise print:
#   Invalid Username or Password
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "admin123":
    print("Login Successful")
else:
    print("Invalid Username or Password")
    