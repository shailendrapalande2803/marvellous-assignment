"""
Explain why strings are immutable in Python and provide an example to illustrate this concept.

what happens internaly when we try to change a string varible?


Strings are immutable in Python because once a string object is created, its value cannot be changed. 
This design choice is made for several reasons, 
including performance optimization and ensuring that strings can be used as keys in dictionaries.   

When you try to change a string variable, 
Python creates a new string object with the new value instead of modifying the original string.
"""


str = "Hello"
str[0] = "h"  # This will raise an error because strings are immutable
