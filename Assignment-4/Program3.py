"""
Predict the output

lst=[10,20,30]
tpl=(10,20,30)
lst[0] = 100
tpl[0] = 100

which line will raise an error and why?

tpl[0] = 100 will raise an error because tuples are immutable in Python, m
eaning their elements cannot be changed after they are created. 
In contrast, lists are mutable, so lst[0] = 100 is valid and will successfully change the first element of the list to 100.

"""