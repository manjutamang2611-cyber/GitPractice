# Write a function celsius_to_fahrenheit that takes a temperature in Celsius and returns the equivalent in Fahrenheit.
# Formula: $F = C \times \frac{9}{5} + 32$
def celsius_to_fahrenheit(c):
    fahrenheit = c * 9/5 + 32
    return fahrenheit
temp = float(input("Enter Celsius: "))
print(celsius_to_fahrenheit(temp))