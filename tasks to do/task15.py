# create a list of numbers and count how many even numbers exist
numbers = [10, 21, 34, 55, 62, 80]
count = 0
for i in numbers:
    if i % 2 == 0:
        count += 1
print("Even numbers =", count)