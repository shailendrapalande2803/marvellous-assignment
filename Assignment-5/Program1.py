"""

What are bytes in Python?
why bytes are immutable?

In Python, bytes are a built-in data type that represents a sequence of bytes (8-bit values). 
They are used to handle binary data, such as files, network protocols, and other low-level data structures. 
A bytes object is created by prefixing a string with a 'b', like this: b'hello'.

Bytes are immutable, meaning once a bytes object is created, its contents cannot be changed. 
This immutability ensures that the binary data remains consistent and prevents accidental modifications.

what is the use of bytes in python?
Bytes are used in Python for various purposes, including:
1. File I/O: Reading and writing binary files.
2. Network communication: Sending and receiving data over sockets.
3. Data serialization: Storing and transmitting data in a compact binary format.

"""

data = b'hello'

print(data)  # Output: b'hello'