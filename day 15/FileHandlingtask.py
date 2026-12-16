# File handling
# register/login choice to user
# if register
#     get username and password from user and store it in a file
# if login:
# get username and password from user and check in file
# check if username exists in the file and if the entered password is correct
# if doent not exist: print a statment(eg: user not found, invalid credential)
# if the username and password is correct:
#     show three options: 1. Show detail 2. Add balance 3. Withdraw, 4. exit
#     if choice is 1: show the userdetail (username, balance)
#     if choice is 2: get amount from user, and add the amount to the balance and update balance then store in the file and print
#     if choice is 3(optional): get amount from user, check if the amount is less than the balance: if yes: subtract the amount from balance and save it the file , if no: print a statement
#     if choice is 4: end the program
#     if wrong choice: show three options

# Register
def register():
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    f = open("users.txt", "a")
    f.write(username + "," + password + ",0\n")
    f.close()
    print("Registration Successful")


# Login
def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    f = open("users.txt", "r")
    users = f.readlines()
    f.close()
    for user in users:
        data = user.strip().split(",")
        if data[0] == username:

            if data[1] == password:
                print("Login Successful")
                menu(username)
                return

            else:
                print("Invalid Password")
                return

    print("User Not Found")


# Menu
def menu(username):

    while True:

        print("\n1. Show Detail")
        print("2. Add Balance")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            show_detail(username)

        elif choice == "2":
            add_balance(username)

        elif choice == "3":
            withdraw(username)

        elif choice == "4":
            break

        else:
            print("Invalid Choice")


# Show Detail 
def show_detail(username):

    f = open("users.txt", "r")

    for line in f:

        data = line.strip().split(",")

        if data[0] == username:
            print("Username:", data[0])
            print("Balance:", data[2])

    f.close()


# Add Balance 
def add_balance(username):

    try:

        amount = float(input("Enter Amount: "))

        f = open("users.txt", "r")
        users = f.readlines()
        f.close()

        f = open("users.txt", "w")

        for line in users:

            data = line.strip().split(",")

            if data[0] == username:
                balance = float(data[2])
                balance += amount
                line = data[0] + "," + data[1] + "," + str(balance) + "\n"

            f.write(line)

        f.close()

        print("Balance Added Successfully")

    except:
        print("Invalid Amount")


# Withdraw 
def withdraw(username):

    try:

        amount = float(input("Enter Amount: "))

        f = open("users.txt", "r")
        users = f.readlines()
        f.close()

        f = open("users.txt", "w")

        for line in users:

            data = line.strip().split(",")

            if data[0] == username:

                balance = float(data[2])

                if amount <= balance:

                    balance -= amount
                    line = data[0] + "," + data[1] + "," + str(balance) + "\n"

                else:
                    print("Insufficient Balance")

            f.write(line)

        f.close()

    except:
        print("Invalid Amount")


# Main Program 
while True:

    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Thank You")
        break

    else:
        print("Invalid Choice")