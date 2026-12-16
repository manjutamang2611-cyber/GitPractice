# Logical operator: used to combine multiple conditions or reverse a condition. OUTPUT: Boolean datatype

a = 10
b = 5
c = 15
# AND: if all conditions are true then OUTPUT: true, otherwise false
print(a > b and a < c)

# OR: if at least one condition is true the OUTPUT: true otherwise false
print(a > b or a < c)

# NOT: if input is true the OUTPUT: false and vice versa
print(not(a > b and a < c))

# priority: (), not, and, or
