"""
Explain how python manages the memory automatically. Why does the programmer not need to explicitly allocate or free memory in python?
Python uses a private heap space to manage memory.

All Python objects and data structures are located in a private heap. 
The programmer does not have access to this private heap and the interpreter takes care of allocating and freeing memory for Python objects. 
The allocation of heap space for Python objects is done by Python's memory manager. 
The core API of Python provides some tools for programmers to code. Python also has an inbuilt garbage collector,
which recycles all the unused memory and frees the memory and makes it available to the heap space. 
The programmer does not need to explicitly allocate or free memory in Python because the memory management is handled by the Python interpreter and 
its garbage collector. 
This allows programmers to focus on writing code without worrying about memory management issues such as memory leaks or dangling pointers.


Python handles memory for you through a private heap, automatic allocation, and automatic reclamation (reference counting plus a cyclic garbage collector). 
The programmer never calls malloc or free because the interpreter does it on their behalf

1. Everything lives on a private heap

All Python objects (ints, strings, lists, functions, instances) are stored in a private heap managed by the interpreter.

x = [1, 2, 3]

Python's memory manager allocates space for the list object, stores the data, and makes the name x refer to it. You never specify how many bytes you need.
For small objects (512 bytes or less), CPython uses a specialized allocator called pymalloc. 
It grabs large chunks (arenas) from the OS and carves them into pools for fixed-size blocks. 

This is much faster than asking the OS for memory every time. Larger objects go to the system's malloc.


2. Reference counting (the primary mechanism)

Every object carries a counter of how many references point to it.

import sys

a = [1, 2, 3]
print(sys.getrefcount(a))  # 2 (one for `a`, one for the argument to getrefcount)

b = a
print(sys.getrefcount(a))  # 3

del b
print(sys.getrefcount(a))  # 2

The count goes up when you assign the object to another name, put it in a container, or pass it to a function. 
It goes down when a name is reassigned or deleted, a container is destroyed, or a function returns and its local variables go out of scope.

When the count reaches 0, the object is freed immediately.


x = 10
x = "Ten"   # the int 10 loses its reference; if the count hits 0, it's reclaimed

(Small integers from -5 to 256 are cached and reused by CPython, so they aren't actually freed. A larger object would be.)



3. The cyclic garbage collector (the safety net)

Reference counting has one weakness: reference cycles.

a = []
b = []
a.append(b)
b.append(a)

del a
del b

Here a and b still reference each other, so each has a count of 1 even though nothing in your program can reach them anymore. 
Reference counting alone would never free them.

To solve this, Python includes a cyclic garbage collector (the gc module). 
It periodically scans container objects (lists, dicts, class instances) to 
find groups that reference only each other and are unreachable from the rest of the program, then frees them.

It uses a generational strategy: new objects start in generation 0 and are checked often. 
Objects that survive get promoted to older generations, which are checked less frequently, since long-lived objects are less likely to become garbage.

import gc
gc.collect()          # force a collection
gc.get_threshold()    # see the generation thresholds

"""


import sys

a = [1, 2, 3]
print(sys.getrefcount(a))  # 2 (one for `a`, one for the argument to getrefcount)

b = a
print(sys.getrefcount(a))  # 3

del b
print(sys.getrefcount(a))  # 2          