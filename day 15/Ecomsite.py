# Ecom site
# register/login choice to user
# if register: 
#    get username, password and usertype(buyer/seller) from user and store it in a file
# if login:
#    get username and password from user and check in file
#    check if username exists in the file and if the entered password is correct
#           get usertype: 
#                 if usertype is seller:
#                    show 3 option: 1: show my products, 2. add product, 3. exit
#                    if choice is 1: show the products of the seller: read product detail file and filter it using seller name
#                    if choice is 2: get product name, price from user, seller and store it in a file
#                    if choice is 3: exit
# 
#                 if usertype is buyer:
#                    show 3 option: 1. show products, 2. buy product, 3. exit
#                    if choice is 1: show all products from the file
#                    if choice is 2: ask user for the product name they want to buy, if that product exists show the details, if no then print a statement
#                    if choice is 3: exit
#    if user does not exist: print a statment(eg: user not found, invalid credential)

# REGISTER

def register():

    username = input("Enter Username: ")
    password = input("Enter Password: ")
    usertype = input("Enter User Type (buyer/seller): ").lower()

    f = open("users.txt", "a")
    f.write(username + "," + password + "," + usertype + "\n")
    f.close()

    print("Registration Successful")


# SELLER MENU

def seller_menu(username):

    while True:

        print("SELLER MENU")
        print("1. Show My Products")
        print("2. Add Product")
        print("3. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":

            f = open("products.txt", "r")

            found = False

            for line in f:

                data = line.strip().split(",")

                if data[2] == username:

                    print("\nProduct Name :", data[0])
                    print("Price        :", data[1])
                    found = True

            if found == False:
                print("No Products Found")

            f.close()

        elif choice == "2":

            product = input("Enter Product Name: ")
            price = input("Enter Product Price: ")

            f = open("products.txt", "a")
            f.write(product + "," + price + "," + username + "\n")
            f.close()

            print("Product Added Successfully")

        elif choice == "3":
            print("Logged Out")
            break

        else:
            print("Invalid Choice")


# BUYER MENU

def buyer_menu():

    while True:

        print("BUYER MENU")
        print("1. Show Products")
        print("2. Buy Product")
        print("3. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":

            f = open("products.txt", "r")

            found = False

            for line in f:

                data = line.strip().split(",")

                print("\nProduct :", data[0])
                print("Price   :", data[1])
                print("Seller  :", data[2])

                found = True

            if found == False:
                print("No Products Available")

            f.close()

        elif choice == "2":

            product = input("Enter Product Name: ")

            f = open("products.txt", "r")

            found = False

            for line in f:

                data = line.strip().split(",")

                if data[0].lower() == product.lower():

                    print("\nProduct Found")
                    print("Product :", data[0])
                    print("Price   :", data[1])
                    print("Seller  :", data[2])

                    found = True
                    break

            if found == False:
                print("Product Not Found")

            f.close()

        elif choice == "3":
            print("Logged Out")
            break

        else:
            print("Invalid Choice")


# LOGIN

def login():

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    f = open("users.txt", "r")
    users = f.readlines()
    f.close()

    for line in users:

        data = line.strip().split(",")

        if data[0] == username:

            if data[1] == password:

                print("Login Successful")

                if data[2].strip().lower() == "seller":
                    seller_menu(username)

                elif data[2].strip().lower() == "buyer":
                    buyer_menu()

                return

            else:
                print("Invalid Password")
                return

    print("User Not Found")


# MAIN PROGRAM 

while True:

    print("ECOM SITE")
    print("1. Register")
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