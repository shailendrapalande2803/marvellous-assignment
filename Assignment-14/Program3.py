"""
function return maximum number
"""

maxNumber = lambda no1,no2 : no1 if (no1>no2) else no2


def main():
    no1=int(input("Enter the no.1 : "))
    no2=int(input("Enter the no.2 : "))
    print("Maximum number is ", maxNumber(no1,no2))

if __name__ == "__main__":
    main()