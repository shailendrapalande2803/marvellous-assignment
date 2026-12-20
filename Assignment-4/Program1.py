"""
Difference between List and Tuple in python
in terms of 
Mutability
Memory
performance
Use cases
"""

list=[10,20,30]
print(list)

tuple=(10,20,30)
print(tuple)

#Mutability - List is mutable and tuple is immutable

list[0]=11
print(list)
#tuple[0]=11 # tuple[0]=11 # Runtime Error TypeError: 'tuple' object does not support item assignment

from sys import getsizeof

"""
Memory

Tuple: 64 bytes
Fixed header: about 40 bytes (refcount, type, size, and GC bookkeeping)
Plus 3 slots * 8 bytes = 24
Total: 40 + 24 = 64

Because a tuple can never change size, it allocates exactly what it needs.

List: 120 bytes
Header: about 56 bytes (it also stores a pointer to a separate array, plus a size and a capacity)
Plus a separate array of element pointers
120 * 56 = 64 bytes, which is 8 slots, not 3
"""

print("Size of List : ",getsizeof(list))
print("Size of Tuple : ",getsizeof(tuple))


"""
Performance
Tuple is faster as compared to list

Constant folding: (10, 20, 30) with literal values is built once at compile time and stored as a constant. 
At runtime Python just loads it. A list literal must allocate a new list and fill it every time.
Free lists: CPython recycles small tuples, so allocation is cheap.
No spare capacity: a tuple allocates exactly what it needs, so there's less memory to set up and touch.

"""

import timeit

# Creation
print(timeit.timeit("[10, 20, 30]", number=10_000_000))
print(timeit.timeit("(10, 20, 30)", number=10_000_000))

# Indexing
print(timeit.timeit("x[1]", setup="x = [10, 20, 30]", number=10_000_000))
print(timeit.timeit("x[1]", setup="x = (10, 20, 30)", number=10_000_000))

# Iteration
print(timeit.timeit("for i in x: pass", setup="x = list(range(1000))", number=100_000))
print(timeit.timeit("for i in x: pass", setup="x = tuple(range(1000))", number=100_000))


"""
Use Cases

Tuple - Fixed records, dictionary keys, constants
List - Collections that change


"""

