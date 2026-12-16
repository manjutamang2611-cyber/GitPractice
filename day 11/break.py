# break: end the loop- ignore the lines of code after break statements and doesnot recheck the condition, read the new line after while block
a = 0
b = 5

while a < b:
    print("Hello", a)
    a += 1
    break
    print("After break")

print("New line")

# continue: skip current loop and start a new loop- ignore the remaining lines of code after continue statement and recheck the condition
a = 0
b = 5

while a < b:
    a += 1
    if a == 3:
        continue
    print("Hello", a)

print("New line")