# Identity operator: checks if the values are equal and the memory location is same/identical

a = 10
b = 15
print(id(a))
print(id(b))

# is: if identical OUTPUT: true, otherwise false
print(a is b)

# is not: if identical OUTPUT: false, otherwise true
print(a is not b)