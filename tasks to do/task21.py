# 6. Backend Menu 
# Create this menu using a while loop.
# 1. Login
# 2. Register
# 3. Exit
# The program should keep displaying the menu until the user chooses Exit.
while True:
    print("\n1. Login")
    print("2. Register")
    print("3. Exit")
    choice = input("Choose option: ")
    if choice == "1":
        print("Login Selected")
    elif choice == "2":
        print("Register Selected")
    elif choice == "3":
        print("Exit")
        break
    else:
        print("Invalid Choice")
