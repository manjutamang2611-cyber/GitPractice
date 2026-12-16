# 1. Write a function is_even that takes one integer and returns True if the number is even, otherwise False.
def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
number = int(input("Enter a number: "))
print(is_even(number))