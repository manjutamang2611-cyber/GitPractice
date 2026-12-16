# Accounting: while loop implement, execption handle, create function
# define a dictionary with username(key) and password(value)
# define a dictionary with username(key) and balance(value)
# get username and password from user
# check if username exists in the dictioanry and if the entered password is correct
# if doent not exist: print a statment(eg: user not found, invalid credential)
# if the username and password is correct:
#     show three options: 1. Show detail 2. Add balance 3. Withdraw, 4. exit
#     if choice is 1: show the userdetail (username, balance)
#     if choice is 2: get amount from user, and add the amount to the balance and update balance and print
#     if choice is 3: get amount from user, check if the amount is less than the balance: if yes: subtract the amount from balance, if no: print a statement
#     if choice is 4: end the program
#     if wrong choice: show three options


# Username and Password Dictionary
users = {
    "manju": "1234",
    "ram": "abcd",
    "hari": "pass123"
}

# Username and Balance Dictionary
balances = {
    "manju": 5000,
    "ram": 3000,
    "hari": 7000
}

# Function
def menu(username):

    while True:
        print("MENU")
        print("1. Show Detail")
        print("2. Add Balance")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nUsername:", username)
            print("Balance:", balances[username])

        elif choice == "2":
            try:
                amount = float(input("Enter amount to add: "))
                balances[username] += amount
                print("Balance Updated:", balances[username])

            except:
                print("Invalid Amount")

        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: "))

                if amount <= balances[username]:
                    balances[username] -= amount
                    print("Remaining Balance:", balances[username])

                else:
                    print("Insufficient Balance")

            except:
                print("Invalid Amount")

        elif choice == "4":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")


# Login
while True:

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username in users:

        if users[username] == password:
            print("Login Successful")
            menu(username)
            break

        else:
            print("Invalid Password")

    else:
        print("User Not Found")