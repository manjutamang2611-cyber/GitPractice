# args: a parameter takes multiple positional arguments
# * followed by parameter is used to define args
# data formats to tuple

# req: add all the data sent bu user
def sum(*args):
    print(args)
    total = 0
    for i in args:
        total += i
    return total


x = sum(10,5,5)
print(x)

# kwargs: a parameter takes multiple keyword arguments
# data formats to dictionary

def intro(**kwargs):
    print(kwargs)
    # print(kwargs.items())
    # print(kwargs.keys())
    # print(kwargs.values())
    for i,j in kwargs.items():
        print(f"{i}: {j}")
    
intro(age = 23, name = 'manju', contact= '6544855')
intro(age = 30, name = 'ram', contact= '75637437')
intro(age = 25, name = 'shyam', contact= '5352325')