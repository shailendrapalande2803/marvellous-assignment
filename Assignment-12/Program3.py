def add(no1,no2):
    return no1+no2
def sub(no1,no2):
    return no1-no2
def mul(no1,no2):
    return no1*no2
def div(no1,no2):
    return no1/no2

def main():
    no1 = int(input("Enter the No1. : "))
    no2 = int(input("Enter the No2. : "))
    print("Addition is ",add(no1,no2))
    print("Subtraction is ",sub(no1,no2))
    print("Multiplication is ",mul(no1,no2))
    print("Division is ",div(no1,no2))
if __name__ == "__main__":
    main()