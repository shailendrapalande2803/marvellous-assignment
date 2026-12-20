"""

Difference between 
x=10
x="Ten"

Above is allowed as in Python the decalration of data type is not required.
Python is dynamically typed. A variable doesn't have a fixed type. 
It's just a name that points to an object, and the type belongs to the object, not the name.
x = 10 makes the name x point to an int object with value 10.
x = "Ten" makes x point to a different object, a str. 
The name is simply rebound. The old 10 object is no longer referenced (and gets garbage collected if nothing else uses it).

"""

x =10
print(x)
x="Ten"
print(x)