"""
Function to return true if even nunber else false
"""


isEven = lambda no1 : no1%2==0
main = lambda : print(isEven(int(input("Enter the number to check Even : "))))

if __name__ == "__main__":
    main()