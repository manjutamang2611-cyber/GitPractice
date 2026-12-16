# Exception handling: the exception raise when user

# try, except block

# try: takes the line that raises exception
# except: takes the block of line that are to be executed when exception rises
try:
    num = int(input("Enter a number:"))
    print( num + 10)
except:
    print("Error")