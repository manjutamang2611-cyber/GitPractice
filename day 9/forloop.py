# forloop: depends on the number of data existing in iterable
# iterable: sequential data (group datatype, string)
a = [1, 2, "apple", 4, 5]

# iteration: process of moving from 0th index to last index of sequential data
# iterator: variable to perform iteration in iterable

# syntax:
# for iterator in iterable:
#     statements

# print numners from 1 to 10 using for loop
for i in range(1, 11):
    print(i)
 
# define a list of numbers, and print the sum of all numbers in list, use for
numbers = [10, 20, 30, 40, 50]
sum = 0
for i in numbers:
    sum += i
print(sum)

# print all the even numbers from 1 to 30. use while
i = 2
while i <= 30:
    print(i)
    i += 2

# get a number from user, print all the odd numbers from 0 - number entered by user use while
num = int(input("Enter a number: "))
i = 1
while i <= num:
    print(i)
    i += 2

# print the patterns:
# *
# **
# ***
# ****
# *****
for i in range(1, 6):
    print("*" * i)

# print patterns
1
12
123
1234
12345
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# print pattern
1
22
333
4444
55555
for i in range(1, 6):
    print(str(i) * i)
    
# define a list of numbers, and print the sum of all numbers in list, multiple by 2 of each number, square of each number, use for
numbers = [10, 20, 30, 40, 50]
sum = 0
for i in numbers:
    sum += i
    print("Number:", i)
    print("Multiply by 2:", i * 2)
    print("Square:", i ** 2)
    print()
print(sum)
