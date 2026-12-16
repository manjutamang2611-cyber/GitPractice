# Nested if statements
# Requiremnets:
# get age of user


# if age is greater than 16, 
# print a statement("you are eligible to apply for a driving licence.")
# ask user if they already have a license(y/n)?
#       if yes, print a statement
#       if no, print a statement
#       else, print a statement


# if age is less than 16, 
# print a statement("you arenot eligible to apply for a driving licence.")
# ask user if they want to have a license(y/n)?
#      if yes, print a statement
#      if no, print a statement

age = int(input("Enter your age:"))
if age >= 16:
    print("you are eligible to apply for a driving license")
    yn = input("Do you have a driving license?(y/n):")
    if yn == 'y':
        print("Easy trasportation")
        # ask user about the type of license
    elif yn == 'n':
        print("You should get a license")
    else:
        print("Invalid input.")
elif age < 16:
    print("you are not eligible for driving")
    yn = input("Will you get a license in future?(y/n)")
    if yn == 'y':
        print("Great")
    elif yn == 'n':
        print("You should get one.")
    else:
        print("Invalid input.")
yes = ['y', 'yes', 'Yes', 'YES']
no = ['n', 'no', 'No', 'NO']
    
    
