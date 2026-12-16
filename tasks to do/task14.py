# create a list of numbers. find the largest number
numbers = [20,45,10,75,50]
largest = numbers[0]
for i in numbers:
    if i > largest:
        largest = i
print("Largest = ",largest)