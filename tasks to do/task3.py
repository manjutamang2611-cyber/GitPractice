# 3. Product Purchase 
# A product has 20 items in stock.
# Requirements:
# * Ask the user how many items they want.
# * If enough stock is available:
#   * Print:
#     Order Confirmed
# * Otherwise print:
#   Not Enough Stock

stock = 20
items = int(input("How many items do you want? "))
if items <= stock:
    print("Order Confirmed")
else:
    print("Not Enough Stock")