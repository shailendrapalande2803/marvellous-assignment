"""
Accept number from user return true if it is divisible by 5 otherwise return false
"""

def fun(no):
    if(no %5 == 0):
        return True
    else:
        return False

def main():
    print(fun(int(input("Enter the number : "))))

if __name__ == "__main__":
    main()