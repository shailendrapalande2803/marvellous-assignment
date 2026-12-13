#Id Function returns the address of variable

a=10
print(id(a))


#the value returned by id() are same for two different variables holding the same value - Yes
a=10
b=10
print(id(a))
print(id(b))