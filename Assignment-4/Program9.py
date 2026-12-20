"""
predict the output:

r =range(5)
print(r)
print(list(r))

why this is happening?
r is a range object that represents a sequence of numbers from 0 to 4 (5 is not included). 
When you print `r`, it shows the range object itself, which is why you see something like `range(0, 5)`.
When you convert the range object to a list using `list(r)`, it generates a list containing all the numbers in the range, which is `[0, 1, 2, 3, 4]`.
"""

r =range(5)
print(r)
print(type(r))
print(list(r))

