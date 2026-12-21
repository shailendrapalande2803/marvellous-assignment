

def printNumber(no):
    list=[]
    i=1
    for i in range(1,no+1):
        list.append(i)
    return list

def main():
    
    no = int(input("Enter the number : "))
    list = printNumber(no)
    #print(*list) # option to print only number in the list
    for i in list:
        print(i, end=" ")
    print()
if __name__ == "__main__":
    main()