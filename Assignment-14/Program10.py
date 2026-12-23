"""
Function to return largest of 3 numbers
"""
large = lambda no1 ,no2 ,no3 : no1 if (no1>= no2 and no1 >=no3) else (no2 if no2 > no3 else no3)

main = lambda : print("Largest of three number : ", large(int(input("Enter the no.1: ")),int(input("Enter the no.2: ")),int(input("Enter the no.3: "))))
if __name__ == "__main__":
    main()