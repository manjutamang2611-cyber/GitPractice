# Typecasting: process of converting datatype into another datatype
# Implicit: internal process of converting type 
# Explicit: manual process of converting type manually

a = 50
print(type(a))
# convert to string: str()
b = str(a)      # b = "50"
print(type(b))

# convert to integer: int()
c = int(b)
print(type(c))

#x = "abc"
#y = int(x)

# convert to float: float()
d = float(c)
print(d)

# convert to boolean: bool()
print(bool(0))
print(bool(100))

# convert to list: list()
a = "mindrisers"
b = list(a)
print(b)

# convert to tuple: tuple()
c = tuple(b)
print(c)

# convert to set: set()
d = set(c)
print(d)

# convert to dictionary: dict()
x = [(1, "hello"), (2, "hi"), ("name","ram"),("age", 34)]
z = dict(x)
print(z)