def first(a):       # a parameter that takes the function name as an argument
    print("First function call.")
    a()
    print("First function end.")
    
@first  # decorator
def intro():
    print("I am Manju.")
    
@first      # first(sum)
def sum():
    print("sum of 10 and 20 is:", 10 + 20)
    
# first(abc)
