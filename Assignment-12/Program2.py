def factorial(no):
    factList=[]
    i=1
    while(i <= no):
        if(no % i == 0):
            factList.append(i)
        i=i+1
    return factList

def main():
    no = int(input("Enter the Number "))
    print("Factorial of number are : ",*factorial(no))

if __name__ == "__main__":
    main()