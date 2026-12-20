"""
what is difference between function with parameter and function without parameter?
Function with parameter is a function which accepts number of parameter while calling the function.
Function without parameter is a function which does not accept any parameter while calling the function.

"""
def function_with_param(name,marks,age):
    print("Name : ",name," Marks : ",marks," Age : ",age)


"""
Functions without parameter - not need to pass any parameter while calling the function
"""

def function_without_param():
    print("Inside function without parameter")

def main():
    function_with_param("Shailendra",79.78,37)
    function_without_param()

if __name__ == "__main__":
    main()