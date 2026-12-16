# 4.Write a function power that takes two parameters: base and exponent (default value = 2).
# It should return base raised to the power of exponent. Test both with and without the second argument.
def power(base, exponent=2):
    return base ** exponent
print(power(5))
print(power(2, 3))