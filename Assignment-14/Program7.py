"""
Function to return true if divisibale by 5
"""


isDivBy5 = lambda no1 : no1%5 ==0
main = lambda : print(isDivBy5(int(input("Enter the number to check divisible by 5: "))))

if __name__ == "__main__":
    main()