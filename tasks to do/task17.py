# While loop
# 1. First, ask the user “Are we there yet?” using the input() function and store it in an answer variable.
# Then, create a while loop that asks the user “Are we there yet?” again. Keep asking them this over and over until they respond with “Yes”.
answer = input("Are we there yet? ")
while answer != "Yes":
    answer = input("Are we there yet? ")
print("Finally!")
