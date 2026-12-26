"""
Create module arithmetic and take input from user to perform the operation
addition,subtraction,multiplication,division
"""

from Arithmetic import *

def main():
    no1 = int(input("Enter the no1 : "))
    no2 = int(input("Enter the no2 : "))
    print("Addition is : ",add(no1,no2))
    print("Subtraction is : ",sub(no1,no2))
    print("Multilication is : ",mul(no1,no2))
    print("Division is : ",div(no1,no2))

if __name__ == "__main__":
    main()