"""
Predict the output:

b=bytes([65,66,67])

print(b)  # Output: b'ABC'

# Explain how numbers are converted internally to bytes in python?
# In Python, when you create a bytes object using a list of integers, each integer in the list represents a byte value in the range of 0 to 255.
# The `bytes()` constructor takes this list of integers and converts each integer to its corresponding byte representation.
# Internally, Python uses the ASCII or Unicode encoding to map these integer values to their respective byte values.
# For example, the integer 65 corresponds to the ASCII character 'A', 66 corresponds to 'B', and 67 corresponds to 'C'.
# Therefore, when you create a bytes object with the list [65, 66, 67], it results in the bytes object b'ABC', 
# where each byte represents the ASCII characters 'A', 'B', and 'C' respectively.  

"""

b=bytes([65,66,67])

print(b)