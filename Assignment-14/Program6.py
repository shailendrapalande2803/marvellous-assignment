"""
Function to return true if odd number else false
"""


isOdd = lambda no1 : no1%2 !=0
main = lambda : print(isOdd(int(input("Enter the number to check odd number : "))))

if __name__ == "__main__":
    main()