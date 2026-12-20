"""
what is a dictonary in python?
A dictionary in Python is a built-in data type that allows you to store and manage data in key-value pairs. 
It is an unordered collection of items where each item consists of a unique key and its associated value. 
Dictionaries are mutable, meaning you can change their contents after creation. 
They are defined using curly braces {} and the key-value pairs are separated by colons (:)

explain
key-value pair
why key must be immutable? 
why duplicate keys are not allowed?

key-value pair is a fundamental concept in dictionaries where each unique key is associated with a specific value. 
The key serves as an identifier for the value, allowing you to retrieve or modify the value using the key.

key should be immutable because dictionaries use a hash table to store key-value pairs. 
When you use a key to access a value in a dictionary, 
Python computes the hash of the key to determine where to store or retrieve the value.

duplicate keys are not allowed in dictionaries because each 
key must be unique to ensure that each value can be accessed unambiguously.

"""

my_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(my_dict)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York'}
print(my_dict["name"])  # Output: Alice
print(my_dict["age"])   # Output: 30
print(my_dict["city"])  # Output: New York