#datatype:
# float
# integer 

#string:used to store text data or character
my_str = 'this is a string'
my_strr="he's dog is\"lily\""
my_strr=""
print(my_str)
print(type(my_str))

#integer:number stores whole niumber
my_num = 15
my_str = "15"
print(my_num)
print(type(my_num))
print(type(my_str))

#float: stores decimal points   withdecimal points
my_float=15.8
print(my_float)
print(type(my_float))

#boolean(bool):store "true or false " used in condition and comparisons
my_bool=True
print(my_bool)
print(type(my_bool))

#None datatype:
a=None
print(a)
print(type(a))

#group datatype
#List:[]is used to define list,multiple data of multiple datatypes,mutable(changeable),oreder types
my_list=["hello", 50, 15.5, True]
print(type(my_list))
print(my_list)

#tuples:() is used to define tuples stores  multiple  itmes in single variable,unmutable(unchageable)my_list=["hello", 50, 15.5, True]
my_tuples=("hello", 50, 15.5, True)
print(type(my_tuples))
print(my_tuples)

#set : {} used to define set, multiple data of multiple datatype, unordered datatypes, remove duplicate data
my_set = {"hello", 50, 15.5, True, None,  "hi", "welcome"}
print(my_set)
print(type(my_set))

#Dictionary: {} is used to define dictionary, key:value pair, key must be unique
my_dict = {
    "key":"value",
    "name":"ram",
    "age":20,
    "address":"ktm"
}
print(my_dict)
print(type(my_dict))