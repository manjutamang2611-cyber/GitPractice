# 5. Write a function max_of_two that takes two numbers and returns the larger one (without using the built-in max() function).
def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b
print(max_of_two(10, 20))