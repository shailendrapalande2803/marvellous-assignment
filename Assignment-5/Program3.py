"""
what is difference between bytes and bytearray in python?


In Python, both `bytes` and `bytearray` are used to represent sequences of bytes, but they have some key differences:
1. Mutability:
   - `bytes`: Immutable, meaning once created, its contents cannot be changed.
   - `bytearray`: Mutable, allowing you to modify its contents after creation.
2. Creation:
   - `bytes`: Created using the `bytes()` constructor or by prefixing a string with `b`, like `b'hello'`.
   - `bytearray`: Created using the `bytearray()` constructor, which can take an iterable of integers (0-255) or a bytes-like object.
3. Use Cases:
   - `bytes`: Suitable for representing fixed binary data, such as file contents or network packets.
   - `bytearray`: Useful when you need to manipulate binary data, such as modifying file contents or constructing binary messages dynamically.
4. Methods:
   - `bytes`: Has a limited set of methods since it is immutable.
   - `bytearray`: Has additional methods for modifying its contents, such as `append()`, `extend()`, and `insert()`.
5. Performance:
    - `bytes`: Generally faster for read-only operations due to its immutability.
    - `bytearray`: May have slightly more overhead for mutable operations, but provides flexibility for data manipulation.

    example:
    b = bytes([65, 66, 67])  # Immutable bytes object
    ba = bytearray([65, 66, 67])  # Mutable bytearray

"""

b = bytes([65, 66, 67])  # Immutable bytes object
ba = bytearray([65, 66, 67])  # Mutable bytearray
print(b)  # Output: b'ABC'
print(ba)  # Output: bytearray(b'ABC')
#b[0] = 97  # This will raise a TypeError since bytes are immutable
ba[0]= 97  # Modifying the first byte of the bytearray

print(b)  # Output: b'ABC'
print(ba)  # Output: bytearray(b'aBC')
