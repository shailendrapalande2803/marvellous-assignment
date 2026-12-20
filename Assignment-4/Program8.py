"""
what is range data type in python?
how is it different from list data type in python?


In Python, the `range` data type is used to represent a sequence of numbers. 
It is commonly used in for loops to iterate over a sequence of numbers. 
The `range` function generates a sequence of numbers starting from a specified start value (default is 0) up to, but not including, a specified stop value. 
It can also take an optional step value to specify the increment between each number in the sequence.

"""

print("---range(5)----")
for i in range(5):
    print(i)
print("---range(2, 10, 2)---")
for i in range(2, 10, 2):
    print(i)
print("---range(10, 2, -2) --") 
for i in range(10, 2, -2):
    print(i)