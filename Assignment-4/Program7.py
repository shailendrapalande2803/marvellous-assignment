"""

predict the output:
d={1:"one",1:"ONE",2:"Two"}

why this happpens?
1 key is value is overwritten by the second key-value pair because dictionaries do not allow duplicate keys.

"""

d={1:"one",1:"ONE",2:"Two"}

print(d)