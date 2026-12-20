"""
predict the output

s="Python"
print(id(s))
s=s+"3"
print(id(s))
why id changes after concatenation? 
because strings are immutable in Python. When you concatenate a new value to the string, 
Python creates a new string object with the updated value instead of modifying the original string. 
As a result, the memory address (id) of the string changes after concatenation.
"""

s="Python"
print(id(s))
s=s+"3"
print(id(s))