


def Chkgreater(num1, num2):
    if num1>num2:
        return num1
    else:
        return num2 

def main():
    no1= int(input("Enter the number 1"))
    no2= int(input("Enter the number 2"))
    result = Chkgreater(no1,no2)
    print("The greater number is : ",result)

if __name__ == "__main__":
    main()