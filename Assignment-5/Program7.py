"""
what is boolean data type in python?
List all values that evaluate to False in python.


In Python, the boolean data type is a built-in data type that can have one of two values: `True` or `False`. 
It is used to represent truth values and is commonly used in conditional statements and logical operations.
Values that evaluate to `False` in Python include:
1. `False` - The boolean value `False`.
2. `None` - The special constant representing the absence of a value.
3. `0` - The integer zero.
4. `0.0` - The floating-point zero.
5. `''` - An empty string.
6. `[]` - An empty list.
7. `{}` - An empty dictionary.
8. `()` - An empty tuple.
"""

print(bool(False))  # Output: False
print(bool(None))   # Output: False
print(bool(0))      # Output: False
print(bool(0.0))    # Output: False
print(bool(''))     # Output: False
print(bool([]))     # Output: False
print(bool({}))     # Output: False
print(bool(()))     # Output: False