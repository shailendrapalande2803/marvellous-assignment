"""
predict the output:

x=None
print(type(x))
print(x== False)
Explain the result :

In the given code snippet, `x` is assigned the value `None`, which is a special constant in Python that represents the absence of a value or a null value.
When we print `type(x)`, it will output `<class 'NoneType'>`, indicating that `x` is of type `NoneType`. 
When we compare `x` with `False` using the equality operator `==`, it will return `False` because `None` is not equal to `False`. 
In Python, `None` is distinct from `False`, `0`, and an empty string (`""`), and they are not considered equivalent.
"""

x=None
print(type(x))
print(x== False)