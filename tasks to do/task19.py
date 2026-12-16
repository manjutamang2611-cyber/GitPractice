# 4. Login Retry 
# Create a login system.
# Requirements:
# * Username: `admin`
# * Password: `admin123`
# * Allow 3 attempts.
# * If login succeeds:
#   Welcome Admin
# * If all three attempts fail:
#   Account Locked
# Use a while loop.
attempt = 0
while attempt < 3:
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == "admin" and password == "admin123":
        print("Welcome Admin")
        break
    else:
        print("Invalid Login")
    attempt += 1
if attempt == 3:
    print("Account Locked")
