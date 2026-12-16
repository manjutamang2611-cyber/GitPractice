# Exam Mark Evaluator
# get mark from user(0-100)
# if mark is less than 100 and greater than 90, print a statement (eg: Excellent)
# if mark is less than 90 and greater than 80, print a statement
# if mark is less than 80 and greater than 70, print a statement
# if mark is less than 70 and greater than 60, print a statement
# if mark is less than 60 and greater than 50, print a statement
# if mark is less than 50 and greater than 40, print a statement
# if mark is less than 40 and greater than 30, print a statement
# if mark is less than 30 print a statement
# if mark is less than 0 or greater than 100, print a statment

mark = int(input("Enter your mark (0-100): "))

if mark < 0 or mark > 100:
    print("Invalid Marks")

elif mark <= 100 and mark > 90:
    print("Excellent")

elif mark <= 90 and mark > 80:
    print("Very Good")

elif mark <= 80 and mark > 70:
    print("Good")

elif mark <= 70 and mark > 60:
    print("Above Average")

elif mark <= 60 and mark > 50:
    print("Average")

elif mark <= 50 and mark > 40:
    print("Below Average")

elif mark <= 40 and mark > 30:
    print("Poor")

else:
    print("Fail")
    
# Define a list of usernames
usernames = ["manju", "ram", "hari", "sita", "gita"]

# Get username from user
username = input("Enter username: ")

# Check if username exists
if username in usernames:
    print("Username exists.")
else:
    print("Username does not exist.")