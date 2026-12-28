"""
Accept number from user and return addition of digits in that number
E.G 5187934 = 37
"""
import math

#Exact for any size
def additionOfDigit(no):
    sum = 0
    no = abs(no)
    if(no == 0):
        sume = 0
    else:
        while(no>0):
            rem = no % 10
            no = no//10
            sum = sum + rem
    return sum

def main():
    no = int(input("Enter the number : "))
    print("Addition of digit in number using Loop : ",additionOfDigit(no))
if __name__ == "__main__":
    main()