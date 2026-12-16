# 5. Shopping Cart (Intermediate)
# Item price = $50
# Requirements:
# * Ask the user how many items they want.
# * Calculate the total price.
# * If the total is greater than $200, print:
#   Discount Applied
# * Otherwise print:
#   No Discount
# * Finally print the total amount.
price = 50
quantity = int(input("How many items do you want? "))
total = price * quantity
if total > 200:
    print("Discount Applied")
else:
    print("No Discount")
print("Total Amount =", total)