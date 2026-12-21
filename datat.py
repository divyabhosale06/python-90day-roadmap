
# Output: Hello Aarav
# Data Types Practice # 1. boolean
 
#size = 1
#is_negative = size < 0

#print("Size value:", size)
#print("Is size less than 0?", is_negative)
#print("Data type:", type(is_negative))

# 2. None Data Type

# def greet(name):
#     #return "Hello " + name  
#  print("Hello", name)
#  # If a function finishes running without hitting a return statement, 
#  # Python automatically returns None.
# result = greet("Aarav")
# print(result)  


# 3. Number Data Type
 
# a = 10
# print(a)
# print(type(a))

#print(0xFF) -- for binary NUM   output ---> 255 hexadecimal num
# 0b or 0B binary , 0o or 0O ocatal, 0x or 0X hexadecimal

#complex num
# x = 3+4j
# print(x.real)

# # string datatype
# s1="Hello"
# s2="hi"
# print(s1)

#List data type
# first = [10,20,30]
# second = ["one" , "two" , "three"]
# print(first)
# print(second)
# print(first*2+second)

# # convert string to a list
# p = "python"
# print(p)
# l=list(p)
# print(l)

# colors = ("red", "green", "blue", "pink", "yellow") #--list

# # 1. Accessing items by index (starts at 0)
# print(colors[0])   # Output: red
# print(colors[-2])  # Output: blue (last item)

# # 2. Checking length
# print(len(colors)) # Output: 3

# # 3. Tuple Unpacking (assigning items to variables at once)
# first, second, third, *fourth = colors   
#  ----using * here we can include all the list values in it without adding extra num here, first, second, third, *fourth. and
#adding more elements in list

# print(second)      # Output: green

# dictionary dtype-used in large amount of data. enclosed in{}
dict1={1:"first", "second":2}
print(dict1)
print(type(dict1))
# Fix: Make sure every item has a colon (key: value)
#dict1 = {1: "first", "second": 2}
dict1[3] = "third"
print(dict1)

print(dict1.keys())