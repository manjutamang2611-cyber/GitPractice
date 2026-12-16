# 8. Write a function sum_of_list that takes a list of numbers and returns their sum (without using the built-in sum() function).
def sum_of_list(numbers):
    total = 0
    for i in numbers:
        total += i
    return total
numbers = [10,20,30,40]
print(sum_of_list(numbers))