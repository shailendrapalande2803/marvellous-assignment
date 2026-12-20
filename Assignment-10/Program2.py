

def summation(no): 
    sum = 0
    for i in range(1,no+1):
        sum = sum + i
    return sum

def main():
    no = int(input("Enter the numnber : "))
    print("Sum of natural numbers : ",summation(no))

if __name__ == "__main__":
    main()