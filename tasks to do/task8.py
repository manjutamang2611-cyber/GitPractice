# 8. Create a weight conversion program that:
# Asks the user what their Earth weight is (as a float).
# Asks the user for a planet number (as an int).
# Then, use an if/elif/else statement to calculate the user's weight on the destination planet.
# To calculate the user's weight:
# destination weight=Earth weight × relative gravity
# Number	Planet	Relative Gravity
# 1	Mercury	0.38
# 2	Venus	0.91
# 3	Mars	0.38
# 4	Jupiter	2.53
# 5	Saturn	1.07
# 6	Uranus	0.89
# 7	Neptune	1.14
# If the user enters a planet number outside of 1 - 7, print a message that says 'Invalid planet number'.
weight = float(input("Enter Earth weight: "))
planet = int(input("Enter planet number (1-7): "))
if planet == 1:
    print("Weight on Mercury:", weight * 0.38)
elif planet == 2:
    print("Weight on Venus:", weight * 0.91)
elif planet == 3:
    print("Weight on Mars:", weight * 0.38)
elif planet == 4:
    print("Weight on Jupiter:", weight * 2.53)
elif planet == 5:
    print("Weight on Saturn:", weight * 1.07)
elif planet == 6:
    print("Weight on Uranus:", weight * 0.89)
elif planet == 7:
    print("Weight on Neptune:", weight * 1.14)
else:
    print("Invalid planet number")
