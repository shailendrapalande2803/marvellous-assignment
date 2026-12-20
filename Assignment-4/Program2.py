"""
Whhy tuple are faster than list ?
In which real world scenario you prefer a tuple over list ?


Tuple are immutable and can not be modifiable 

List are mutable and can be increased as per requirement


Tuple - if we are sure with the data that is fixed, we can use tuple, for constant, keys e.g - 
List - if we are not sure with the data size and it can be modifiable e.g  - 

"""


list = [10,20,30,40]
list[0] = 11
print(list)


tuple =(10,20,30,40)
#tuple[0]=11 # Runtime Error






