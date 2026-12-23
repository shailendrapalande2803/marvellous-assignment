"""
Function to return addition of 2 number
"""
addition = lambda no1 ,no2: no1+no2
main = lambda : print("Addition is : ", addition(int(input("Enter the no.1: ")),int(input("Enter the no.2: "))))
if __name__ == "__main__":
    main()