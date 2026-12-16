# 4. Admin Panel
# Ask the user to log in.
# If login is successful, display:
# 1. View Users
# 2. View Products
# 3. Logout
# Otherwise display:
# Access Denied
username = input("Username: ")
password = input("Password: ")
if username == "admin" and password == "admin123":
    print("1. View Users")
    print("2. View Products")
    print("3. Logout")
else:
    print("Access Denied")