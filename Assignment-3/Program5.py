"""
what is the difference between print() and return?

print() is a function that displays output on the screen, 
while return is a statement that sends a value back to the caller of the function.    
"""


print("Jay Ganesh...") # this is function name which print the outoput to standard output device i.e Console.


def user_defined_function():
    print("Inside the user_defined_function()")
    return "Jay Ganesh..." # This will return the string Jay Ganesh...


print(user_defined_function()) # - This will print the return value from user_defined_function()