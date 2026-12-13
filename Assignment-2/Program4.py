"""
#What is purpose of getSizeof() - 
sys.getsizeof() tells you how much memory an object takes, in bytes. It lives in the sys module.
"""


import sys

a=10
print(sys.getsizeof(a))
print(sys.getsizeof("string"))
print(sys.getsizeof([1,2,3]))