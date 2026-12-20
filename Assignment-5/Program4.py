"""
Prerdict the output:

ba=bytearray([65,66,67])
ba[0]=97
print(ba)

why is this allowed in python but not in c language?
In Python, `bytearray` is a mutable sequence of bytes, which means you can change its contents after it has been created. 
When you execute `ba[0] = 97`, you are modifying the first byte of the `bytearray` to the value 97 (which corresponds to the ASCII character 'a'). 
This is allowed because `bytearray` is designed to be mutable. 
"""

ba=bytearray([65,66,67])
print(ba)  # Output: bytearray(b'ABC')
ba[0]=97
print(ba)