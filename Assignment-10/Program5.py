

def findOdd(no):
    list = []
    for i in range(1,no+1):
        if(i%2 != 0):
            list.append(i)
    return list

def main():
    no = int(input("Enter the number : "))
    print("All odd numbers till that number", findOdd(no))

if __name__ == "__main__":
    main()