"""
Write a program to display
data type
memory address
size in bytes of a variable entered by user.
"""

from sys import getsizeof
#import sys
#import sys as s
#from sys import *

no=10

print(type(no))
print(id(no))
print(getsizeof(no))