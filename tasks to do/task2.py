# 2. User Registration
# Create a registration system.
# Requirements:
# * Ask for a username.
# * Ask for a password.
# * If the username is empty, print:
#   Username cannot be empty
# * If the password has fewer than 8 characters, print:
#   Password is too short
# * Otherwise print:
#   Registration Successful

username = input("Enter username: ")
password = input("Enter password: ")
if username == "":
    print("Username cannot be empty")
elif len(password) < 8:
    print("Password is too short")
else:
    print("Registration Successful")