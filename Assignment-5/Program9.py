"""
predict the output:

s={10,20,30,10,20}
print(s)
why are some values are missing from the output?

Output: {10, 20, 30}

The output of the code is `{10, 20, 30}` because sets in Python are unordered collections of unique elements. 
When you create a set with duplicate values, such as `10` and `20`, 
Python automatically removes the duplicates and only keeps one instance of each unique value. 
Therefore, the output only contains the unique elements `{10, 20, 30}`. 
"""

s={10,20,30,10,20}
print(s)