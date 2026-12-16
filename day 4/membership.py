# membership operator: used to check value or data exist in a sequential data(group datatype , string data)
# OUTPUT: boolean datatype
x = "I am learning"
# check if l exists in 'x' variable

# in: if the value wxist then OUTPUT: True, otherwise: false
print('l' in x)
print('learn' in x)
print('learning' in x)
print('z' in x)

# not in: if value exists in sequence the OUPUT: False otherwise true
print('l' not in x)
print('z' not in x)

fruits = ['apple', 'banana', 'grapes', 'watremelon', 'papaya', 'mango']
# check if orange exists in the list of fruits
print('orange' in fruits)

# todo
a = [1,2,3]
b = [1,2,3]
# check if a exists in b
print(a == b)

# create a list of username and check if a name exists in the list of username
Usernames = ["ram", "hari", "sita", "gita", "manju"]
print("manju" in Usernames)


# or
# using input() get a name from user and check if the entered name exists in the list of username
usernames = ["ram", "hari", "sita", "gita", "manju"]
name = input("Enter username: ")
print(name in usernames)